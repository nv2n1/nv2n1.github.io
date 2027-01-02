---
title: "Log::ger::Format::Default(3)"
name: "log-ger-format-default"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-format-default/"
description: "Log::ger::Format::Default – Use default Log::ger formatting style"
---

<p>Log::ger::Format::Default – Use default Log::ger formatting style</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::ger::Format 'Default';
 use Log::ger;
 log_debug "Printed as is";
 # will format the log message as: Printed as is
 log_debug "Data for %s is %s", "budi", {foo=&gt;'blah', bar=&gt;undef};
 # will format the log message as: Data for budi is {bar=&gt;undef,foo=&gt;"blah"}</code></pre><h2>DESCRIPTION</h2>
<p>This is the default Log::ger formatter, which: 1) passes the argument as-is if there is only a single argument; or, if there are more than one argument, 2) treats the arguments like <b>sprintf()</b>, where the first argument is the template and the rest are variables to be substituted to the conversions inside the template. In the second case, reference arguments will be dumped using Data::Dmp or Data::Dumper by default (but the dumper is configurable by setting $Log::ger::_dumper; see for example Log::ger::UseDataDump or Log::ger::UseDataDumpColor).</p>
<p>The same code is already included in Log::ger::Heavy; this module just repackages it so it's more reusable.</p> <h2>SEE ALSO</h2>
<p>Log::ger::Format::Join</p>
<p>Log::ger</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
