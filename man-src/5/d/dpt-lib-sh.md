---
title: "dpt-lib.sh(5)"
name: "dpt-lib-sh"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dpt-lib-sh/"
description: "dpt-lib.sh – dpt shell library"
---

<p>dpt-lib.sh – dpt shell library</p> <h2>DESCRIPTION</h2>
<p><b>dpt-lib.sh</b> is sourced by <b>dpt</b>(1) and contains a collection of shell functions and variables which can be used by dpt subcommands written in shell. As a side effect, it also sanity checks if the script is run from a source package directory with a <i>.git/</i> sub directory.</p> <h2>USAGE</h2>
<p>Source the file at the beginning of the shell script as</p>

<pre>    . &quot;${DPT__SCRIPTS:-/usr/share/pkg-perl-tools}/lib/dpt-lib.sh&quot;
</pre> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt>&quot;die&quot;</dt> 
<dd>Parameters: $message <p>Echos &quot;E: $message&quot; to STDERR and exits 1.</p> </dd> 
<dt>&quot;warn&quot;</dt> 
<dd>Parameters: $message <p>Echos &quot;W: $message&quot; to STDERR.</p> </dd> 
<dt>&quot;info&quot;</dt> 
<dd>Parameters: $message <p>Echos &quot;I: $message&quot; to STDERR.</p> </dd> 
<dt>&quot;header&quot;</dt> 
<dd>Parameters: $title <p>Outputs $title with an empty line before and underlined, kind of like a header.</p> </dd> 
<dt>&quot;anykey&quot;</dt> 
<dd>Tells the user to press any key and waits for a keypress.</dd> 
<dt>&quot;promptyesno&quot;</dt> 
<dd>Parameters: $prompt <p>Issues a <b>read()</b> request with y/N options, printing $prompt. Returns true, if 'y' or 'Y' is pressed, false otherwise.</p> </dd> 
<dt>&quot;is_command&quot;</dt> 
<dd>Parameters: $command, $package (optional) <p>Checks if $command can be executed (running &quot;command -v&quot;); returns false, outputs a warning (and optionally a hint to install $package).</p> </dd> 
<dt>&quot;is_installed&quot;</dt> 
<dd>Parameters: $package_name, $minimum_package_version (optional) <p>Checks if $package_name is installed, optionally at $minimum_package_version, and returns false with a warning otherwise.</p> </dd> 
<dt>&quot;is_pkg_perl&quot;</dt> 
<dd>Checks if debian/control contains the Debian Perl Group email address.</dd> 
<dt>&quot;gitddiff&quot;</dt> 
<dd>Offers to show the diff against the last debian/ tag, if there is any.</dd> 
<dt>&quot;colored&quot;</dt> 
<dd>Parameters: $color, $text <p>Outputs $text in $color, unless the NO_COLOR environment variable is set.</p> <p>Available colors are (in capital letters): &quot;BLACK&quot;, &quot;RED&quot;, &quot;GREEN&quot;, &quot;YELLOW&quot;, &quot;BLUE&quot;, &quot;MAGENTA&quot;, &quot;CYAN&quot;, &quot;WHITE&quot;.</p> </dd> 
<dt>&quot;extra_colored&quot;</dt> 
<dd>Parameters: $color, $bgcolor, $text <p>Outputs $text in foreground $color on $bgcolor, unless the NO_COLOR environment variable is set.</p> <p>Available colors for both foreground and background are (in capital letters): &quot;BLACK&quot;, &quot;RED&quot;, &quot;GREEN&quot;, &quot;YELLOW&quot;, &quot;BLUE&quot;, &quot;MAGENTA&quot;, &quot;CYAN&quot;, &quot;WHITE&quot;.</p> </dd>
</dl> <h2>AVAILABLE VARIABLES</h2>
<dl> 
<dt>&quot;PKG&quot;</dt> 
<dd>Source package name, from <i>debian/changelog</i>.</dd> 
<dt>&quot;VER&quot;</dt> 
<dd>Source package version, from <i>debian/changelog</i>.</dd> 
<dt>&quot;UVER&quot;</dt> 
<dd>Upstream version, i.e. source package version (from <i>debian/changelog</i>) without epoch and Debian revision.</dd> 
<dt>&quot;DIST&quot;</dt> 
<dd>Source package distribution, from <i>debian/changelog</i>.</dd> 
<dt>Colors</dt> 
<dd>Cf. the colored() function above. <p>For using colors directly, the following variables exist;</p> <p>&quot;C_BLACK&quot;, &quot;C_RED&quot;, &quot;C_GREEN&quot;, &quot;C_YELLOW&quot;, &quot;C_BLUE&quot;, &quot;C_MAGENTA&quot;, &quot;C_CYAN&quot;, &quot;C_WHITE&quot;, plus &quot;C_RESET&quot; to go back from coloring.</p> <p>For background colors, the same colors exist as &quot;BG_C_foo&quot;.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;OOT&quot;</dt> 
<dd>OOT (as in &quot;out-of-tree&quot;), if set, disables the check if a script is run in a source package directory and a Git repository. <p>Can be used as</p>  <pre>    OOT=1 . &quot;${DPT__SCRIPTS:-/usr/share/pkg-perl-tools}/lib/dpt-lib.sh&quot;
    </pre> <p>and is useful for scripts which are run on build results etc.</p> <p>This also means that the variables derived from <i>debian/changelog</i> are not available.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dpt-config</b>(5) for discussion of &quot;$DPT__SCRIPTS&quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2022-2024 gregor herrmann gregoa@debian.org</p>
<p>Copyright 2022 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
