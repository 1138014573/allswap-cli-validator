Name:           multichain-memo-validator
Version:        1.1.0
Release:        1%{?dist}
Summary:        Lightweight C99 CLI for multi-chain crypto address & memo validation

License:        MIT
URL:            https://allswap.io/tools/address-validator
Source0:        https://github.com/1138014573/allswap-cli-validator/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
multichain-memo-validator (allswap-cli-validator) is a zero-dependency C99
command-line utility for validating cryptocurrency wallet addresses and
mandatory destination memos across Bitcoin (Bech32/Legacy), Ethereum/EVM,
Solana, TRON, and TON networks.

%prep
%autosetup -n allswap-cli-validator-%{version}

%build
%make_build CFLAGS="%{optflags}"

%install
install -D -m 0755 allswap-validator %{buildroot}%{_bindir}/multichain-memo-validator

%files
%{_bindir}/multichain-memo-validator

%changelog
* Tue Dec 01 2026 Li Yang <indifferentliyang@gmail.com> - 1.1.0-1
- Initial Fedora RPM package with optional urlscan.io lookup helper
