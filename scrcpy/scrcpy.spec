Name:           scrcpy
Version:        5.2
Release:        1%{?dist}
Summary:        Display and control your Android device (unofficial build)
License:        Apache-2.0
URL:            https://github.com/Genymobile/scrcpy
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{url}/releases/download/v%{version}/scrcpy-server-v%{version}


BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavdevice)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  pkgconfig(sdl3)

Requires:       android-tools

%description
scrcpy mirrors and controls Android devices over USB or TCP/IP.
This is an unofficial community build, not provided or endorsed by the
scrcpy developers.

%prep
echo "24c077cb675b72adfa759e9d46a561585201a999fba172e196de85c71aae7e56  %{SOURCE1}" | sha256sum --check
%autosetup

%build
%meson -Dprebuilt_server=%{SOURCE1}
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_bindir}/scrcpy
%{_datadir}/scrcpy/
%{_mandir}/man1/scrcpy.1*
%{_datadir}/icons/hicolor/256x256/apps/scrcpy.png
%{_datadir}/icons/hicolor/256x256/apps/disconnected.png
%{_datadir}/applications/scrcpy.desktop
%{_datadir}/applications/scrcpy-console.desktop
%{_datadir}/bash-completion/completions/scrcpy
%{_datadir}/zsh/site-functions/_scrcpy
