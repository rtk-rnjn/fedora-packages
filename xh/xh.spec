%global debug_package %{nil}

Name:           xh
Version:        0.26.3
Release:        1%{?dist}
Summary:        Friendly and fast tool for sending HTTP requests (unofficial build)
# Upstream code is MIT; Rust crates keep their own licenses
License:        MIT
URL:            https://github.com/ducaale/xh
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  rust >= 1.85
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  cmake

%description
xh is a friendly and fast tool for sending HTTP requests, similar to HTTPie.
This is an unofficial community build, not provided or endorsed by the
xh developers.

%prep
%autosetup

%build
# Crates are downloaded here, so the COPR project needs network access
cargo build --release --locked

%install
install -Dpm 0755 target/release/xh %{buildroot}%{_bindir}/xh
ln -s xh %{buildroot}%{_bindir}/xhs
install -Dpm 0644 doc/xh.1 %{buildroot}%{_mandir}/man1/xh.1
install -Dpm 0644 completions/xh.bash %{buildroot}%{_datadir}/bash-completion/completions/xh
install -Dpm 0644 completions/xh.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/xh.fish
install -Dpm 0644 completions/_xh %{buildroot}%{_datadir}/zsh/site-functions/_xh

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/xh
%{_bindir}/xhs
%{_mandir}/man1/xh.1*
%{_datadir}/bash-completion/completions/xh
%{_datadir}/fish/vendor_completions.d/xh.fish
%{_datadir}/zsh/site-functions/_xh
