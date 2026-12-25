# Stripped Go binary: skip the debuginfo subpackage
%global debug_package %{nil}

Name:           scc
Version:        4.1.0
Release:        1%{?dist}
Summary:        Fast code counter with complexity estimates (unofficial build)
# Upstream code is MIT; vendored Go modules keep their own licenses
License:        MIT
URL:            https://github.com/boyter/scc
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.26.4

%description
scc counts lines of code, comments and blank lines in many languages,
and estimates complexity.
This is an unofficial community build, not provided or endorsed by the
scc developers.

%prep
%autosetup

%build
export CGO_ENABLED=0
go build -mod=vendor -trimpath -buildmode=pie -ldflags "-s -w" -o %{name} .

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
