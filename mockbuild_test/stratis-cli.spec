Name:           stratis-cli
Version:        V
Release:        D%{?dist}
Summary:        Command-line tool for interacting with the Stratis daemon

License:        Apache-2.0
URL:            https://github.com/stratis-storage/stratis-cli
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# Define plugin attributes for discovering stratisd version requirement
%global _local_file_attrs stratisd
%global __stratisd_path     ^%{_bindir}/stratis$
%global __stratisd_recommends %{_builddir}/find-recommends-stratisd
%global __stratisd_requires %{_builddir}/find-requires-stratisd

BuildRequires:  python3-devel
BuildRequires:  %{_bindir}/a2x

# Exclude the same arches for stratis-cli as are excluded for stratisd
%if 0%{?rhel}
ExcludeArch:    i686
%endif
BuildArch:      noarch

%description
Stratis-cli test build.  This package should not be used in production

%prep
%autosetup

SUFFICIENT_STRATISD=$(%{__python3} -c "ns = {}; exec(open('src/stratis_cli/_version.py').read(), ns); print(ns['__sufficient_stratisd_version__'])")
MINIMUM_STRATISD=$(%{__python3} -c "ns = {}; exec(open('src/stratis_cli/_version.py').read(), ns); print(ns['__minimum_stratisd_version__'])")

cat > %{_builddir}/find-recommends-stratisd <<FIND_RECOMMENDS_EOF
#!/bin/sh
cat >/dev/null # discard the filepaths rpm supplies on stdin
echo "(stratisd >= ${SUFFICIENT_STRATISD} with stratisd < 4.0.0)"
FIND_RECOMMENDS_EOF
chmod +x %{_builddir}/find-recommends-stratisd

cat > %{_builddir}/find-requires-stratisd <<FIND_REQUIRES_EOF
#!/bin/sh
cat >/dev/null # discard the filepaths rpm supplies on stdin
echo "(stratisd >= ${MINIMUM_STRATISD} with stratisd < 4.0.0)"
FIND_REQUIRES_EOF
chmod +x %{_builddir}/find-requires-stratisd

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel
a2x -f manpage docs/stratis.txt

%install
%pyproject_install
%pyproject_save_files -l stratis_cli
%{__install} -Dpm0644 -t %{buildroot}%{_mandir}/man8 docs/stratis.8

%check
%pyproject_check_import

%files -f %{pyproject_files}
%doc README.rst
%{_bindir}/stratis
%{_mandir}/man8/stratis.8*

%changelog
* Fri Mar 22 2233 Stratis Team <stratis-team@redhat.com> - 77.77.77-77
- Update to 77.77.77-77
