# Go build ID only, no DWARF: skip the debuginfo subpackage
%global debug_package %{nil}

Name:           lazygit
Version:        0.69.0
Release:        1%{?dist}
Summary:        Terminal UI for git commands (unofficial build)
# Upstream code is MIT; vendored Go modules keep their own licenses
License:        MIT
URL:            https://github.com/jesseduffield/lazygit
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.26
Requires:       git

%description
lazygit is a simple terminal UI for git.
This is an unofficial community build, not provided or endorsed by the
lazygit developers.

%prep
%autosetup

%build
# Fedora 44 has Go 1.26; fetch a newer toolchain when needed (needs COPR network access)
export GOTOOLCHAIN=go1.27.5+auto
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
