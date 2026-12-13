# Platform support from day one

Each row is an engineering requirement. All seven hosted triples are checked in CI. The initial local results below cover the Rust workspace only. The first qualification milestone requires native Rust execution across the matrix. The installation milestones add real C and C++ consumers. Missing evidence blocks the relevant claim.

| Family | Initial target | Local foundation result | Required installed proof |
| --- | --- | --- | --- |
| Linux | x86_64-unknown-linux-gnu | Native Rust tests | GNU baseline and openSUSE, ELF shared and static |
| Windows | x86_64-pc-windows-msvc | Compile only | MSVC, CRT, DLL, import library, static library and PDB |
| BSD | x86_64-unknown-freebsd | Compile only | FreeBSD native shared and static |
| BSD | x86_64-unknown-netbsd | Compile only | NetBSD native shared and static |
| macOS | aarch64-apple-darwin | Compile only | Apple Silicon, Mach-O, relocation and signing |
| Android | aarch64-linux-android | Compile only | NDK arm64-v8a application on device |
| iOS | aarch64-apple-ios | Compile only | Device XCFramework installation, simulator recorded separately |

FreeBSD and NetBSD are the initial BSD choices. Other BSDs need their own evidence. Expand separately to Linux AArch64 GNU, musl, Windows ARM64 and Intel macOS after corresponding native runs. Declare exact minimum OS, libc, SDK, deployment target, CPU features, toolchain, runtime and compiler flags before offering a binary. Use baseline CPU settings for portable builds. Never distribute a generic target-cpu=native build.

Hosted GitHub CI runs Rust tests on Linux, Windows and macOS. Record the runner’s actual architecture. BSD and mobile execution require separate hosts or devices. No hosted results are claimed by this local record.

## Future Aesynx

Keep portable crates free of std, OS calls, loader conventions and implicit entropy. A thumbv7em-none-eabihf check exercises this constraint. It provides no Aesynx runtime evidence. Wait for Aesynx target, ABI, memory, allocation, panic and entropy contracts before designing a hosted adapter. Keep unavailable services explicit and qualify the resulting port on its own system.
