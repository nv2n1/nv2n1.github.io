---
title: "ui-auto-release(1)"
name: "ui-auto-release"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-release/"
description: "ui-auto-release – a tool from the ui-auto tool box."
---

<p>ui-auto-release – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-release -H&quot;. This is just a copy for convenience: Release an 'ui-auto-enabled' project.</p>
<p> <br/> Notes: Unless in manual checkout mode (-C), always run from <br/> the package's top-level source tree. Unless in automatic mode <br/> (-A), ui-auto-release prints status information and prompts you <br/> before doing anything. All modes may be combined <br/> arbitrarily. See '-P' for configuration documentation.</p>
<p>Usage: ui-auto-release [-h|-H] -c -C arg -s -S arg -d -D arg -Q arg -A -T arg -f arg -F arg -n -R -K -p -P -I</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -c : Checkout mode: Work in a temporary fresh VC checkout (not wd). <br/> -C arg: Checkout mode with explicit VC information; syntax 'VCS/VCPATH'. (implies c) {expert} <br/> - Please see 'ui-auto-uvc --help' an explanation on available VCSes and VCPATH syntax. <br/> - Use 'local/'pwd'' (pwd in backticks) explicitly to just get a copy of your current project wd to work in. <br/> -s : Snapshot mode: Do a snapshot release. <br/> - Auto-generates snapshot versions. <br/> - Omit vc checkins. <br/> - Omit sequents: -vccheck -tags -notify. <br/> -S arg: Snapshot mode with manual version appendix. ['snapshot20250917121156'] (implies s) {expert} <br/> - Example: '~rc1' when your version is already bumped to the upcoming stable. <br/> -d : Debian mode: Do a subsequent Debian package release. <br/> - Taints sequence: +debian_package. <br/> -D arg: Debian mode with extra options for the *-buildpackage run. [' '] (implies d) {expert} <br/> -Q arg: SeQuence tainting: Manually add (+) or remove (-) sequents. {expert} <br/> Meta sequent 'ALL' may be used to affect all sequents. <br/> Available sequents: +vccheck +autonews +autochangelog +bs_prep +release_hook -bs_dist +bs_distcheck +tags +upload +notify +debian_tarball -debian_package <br/> -A : Automatic (non-interactive) mode: Assume defaults for all questions. {expert} <br/> -T arg: Manually set the distribution type: Either 'stable' or 'unstable'. {expert} <br/> -f arg: Project config file location. ['./.ui-auto.conf'] {expert} <br/> -F arg: User config file location. ['&lt;user-home&gt;/.ui-auto.conf'] {expert} <br/> -n : No action mode: Don't actually run sequents, just show what we would do. {expert} <br/> -R : Remove local release files on exit. {expert} <br/> -K : Keep temporary files and directories. {expert} <br/> -p : Print sample project configuration with default values. {expert} <br/> -P : Like -p, but verbosely (i.e., with documentation). {expert} <br/> -I : Print all sequent docs. {expert}</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>
