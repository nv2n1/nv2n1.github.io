---
title: "halcompile(1)"
name: "halcompile"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halcompile/"
description: "halcompile – Build, compile and install LinuxCNC HAL components"
---

<p>halcompile – Build, compile and install LinuxCNC HAL components</p> <h2>SYNOPSIS</h2>
<p>halcompile [--compile|--preprocess|--document|--view-doc] compfile...</p><p>sudo halcompile [--install|--install-doc] compfile...</p><p>halcompile --compile --userspace cfile...</p><p>sudo halcompile --install --userspace cfile...</p><p>sudo halcompile --install --userspace pyfile...</p><p>When personalities are used in a comp file, HAL instances are exported sequentially (typically by the mutually exclusive count= or names= parameters). If the number of exports exceeds the maximum number of personalities, subsequent personalities are assigned modulo the maximum number of personalities allowed.</p><p>By default, the maximum number of personalities is 64. To alter this limit, use the --personalities= option with halcompile. For example, to set the maximum of personality items to 4: [sudo] halcompile --personalities=4 --install ...</p><h2>DESCRIPTION</h2>
<p><b>halcompile</b> performs many different functions:</p>
<ul> <li>Compile <b>.comp</b> and <b>.c</b> files into <b>.so</b> or <b>.ko</b> HAL realtime components (the <b>--compile</b> flag)</li> <li>Compile <b>.comp</b> and <b>.c</b> files into HAL non-realtime components (the <b>--compile --userspace</b> flag)</li> <li>Preprocess <b>.comp</b> files into <b>.c</b> files (the <b>--preprocess</b> flag)</li> <li>Extract documentation from <b>.comp</b> files into <b>.9</b> manpage files (the <b>--document</b> flag)</li> <li>Display documentation from <b>.comp</b> files onscreen (the <b>--view-doc</b> flag)</li> <li>Compile and install <b>.comp</b> and <b>.c</b> files into the proper directory for HAL realtime components (the <b>--install</b> flag), which may require <i>sudo</i> to write to system directories.</li> <li>Install <b>.c</b> and <b>.py</b> files into the proper directory for HAL non-realtime components (the <b>--install --userspace</b> flag), which may require <i>sudo</i> to write to system directories.</li> <li>Extract documentation from <b>.comp</b> files into <b>.9</b> manpage files in the proper system directory (the <b>--install</b> flag), which may require <i>sudo</i> to write to system directories.</li> <li>Preprocess <b>.comp</b> files into <b>.c</b> files (the <b>--preprocess</b> flag)</li>
</ul> <h2>SEE ALSO</h2>
<p><i>Halcompile HAL Component Generator</i> in the LinuxCNC documentation for a full description of the <b>.comp</b> syntax, along with examples</p>
<p><b>pydoc, HAL</b> and <i>Creating Non-realtime Python Components</i> in the LinuxCNC documentation for documentation on the Python interface to HAL components</p>
