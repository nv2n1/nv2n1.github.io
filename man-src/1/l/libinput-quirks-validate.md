---

title: "libinput-quirks-validate(1)"
name: "libinput-quirks-validate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-quirks-validate/"
description: "libinput-quirks – quirk debug helper for libinput"
---

<p>libinput-quirks – quirk debug helper for libinput</p> <h2>SYNOPSIS</h2>
<p>libinput quirks list [--data-dir /path/to/dir] [--verbose] /dev/input/event0</p><p>libinput quirks validate [--data-dir /path/to/dir] [--verbose]</p><p>libinput quirks --help</p><h2>DESCRIPTION</h2>
<p>The <b>libinput quirks</b> tool interacts with libinput's quirks database.</p>
<p>When invoked as <b>libinput quirks list,</b> the tool lists all quirks applied to the given device.</p>
<p>When invoked as <b>libinput quirks validate,</b> the tool checks for parsing errors in the quirks files and fails if a parsing error is encountered.</p>
<p>This is a debugging tool only, its output and behavior may change at any time. Do not rely on the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--data-dir <i>/path/to/dir</i></b></dt> 
<dd>Use the given directory as data directory for quirks files. When omitted, the default directories are used.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--verbose</b></dt> 
<dd>Use verbose output, useful for debugging.</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
