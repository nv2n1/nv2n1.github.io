---
title: "ExtUtils::PL2Bat(3)"
name: "extutils-pl2bat"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-pl2bat/"
description: "ExtUtils::PL2Bat – Batch file creation to run perl scripts on Windows"
---

<p>ExtUtils::PL2Bat – Batch file creation to run perl scripts on Windows</p> <h2>VERSION</h2>
<p>version 0.005</p> <h2>OVERVIEW</h2>
<p>This module converts a perl script into a batch file that can be executed on Windows/DOS-like operating systems. This is intended to allow you to use a Perl script like regular programs and batch files where you just enter the name of the script [probably minus the extension] plus any command-line arguments and the script is found in your <b>PATH</b> and run.</p> <h2>FUNCTIONS</h2> <h3>pl2bat(%opts)</h3>
<p>This function takes a perl script and write a batch file that contains the script. This is sometimes necessary</p>
<ul> <li>&quot;in&quot; <p>The name of the script that is to be batchified. This argument is mandatory.</p> </li> <li>&quot;out&quot; <p>The name of the output batch file. If not given, it will be generated using &quot;in&quot; and &quot;stripsuffix&quot;.</p> </li> <li>&quot;ntargs&quot; <p>Arguments to invoke perl with in generated batch file when run from Windows NT. Defaults to '-x -S %0 %*'.</p> </li> <li>&quot;otherargs&quot; <p>Arguments to invoke perl with in generated batch file except when run from Windows NT (ie. when run from DOS, Windows 3.1, or Windows 95). Defaults to '-x -S &quot;%0&quot; %1 %2 %3 %4 %5 %6 %7 %8 %9'.</p> </li> <li>&quot;stripsuffix&quot; <p>Strip a suffix string from file name before appending a &quot;.bat&quot; suffix. The suffix is not case-sensitive. It can be a regex or a string and a trailing &quot;$&quot; is always assumed). Defaults to &quot;qr/\.plx?/&quot;.</p> </li> <li>&quot;usewarnings&quot; <p>With the &quot;usewarnings&quot; option, &quot; -w&quot; is added after the value of $Config{startperl}. If a line matching &quot;/^#!.*perl/&quot; already exists in the script, then it is not changed and the <b>-w</b> option is ignored.</p> </li> <li>&quot;update&quot; <p>If the script appears to have already been processed by <b>pl2bat</b>, then the script is skipped and not processed unless &quot;update&quot; was specified. If &quot;update&quot; is specified, the existing preamble is replaced.</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code was taken from Module::Build and then modified; which had taken it from perl's pl2bat script. This module is an attempt at unifying all three implementations.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
