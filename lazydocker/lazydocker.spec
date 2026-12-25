# Go build ID only, no DWARF: skip the debuginfo subpackage
%global debug_package %{nil}

Name:           lazydocker
Version:        0.25.2
Release:        1%{?dist}
Summary:        Terminal UI for Docker (unofficial build)
# Upstream code is MIT; vendored Go modules keep their own licenses
License:        MIT
URL:            https://github.com/jesseduffield/lazydocker
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.23
Recommends:     /usr/bin/docker

%description
lazydocker is a simple terminal UI for Docker and Docker Compose.
This is an unofficial community build, not provided or endorsed by the
lazydocker developers.

%prep
%autosetup

%build
export CGO_ENABLED=0
go build -mod=vendor -trimpath -buildmode=pie \
  -ldflags "-s -w -X main.version=%{version} -X main.buildSource=copr" \
  -o %{name}

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
