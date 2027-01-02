---
title: "Log::ger::Util(3)"
name: "log-ger-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-util/"
description: "Log::ger::Util – Utility routines for Log::ger"
---

<p>Log::ger::Util – Utility routines for Log::ger</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>DESCRIPTION</h2>
<p>This package is created to keep Log::ger as minimalist as possible.</p> <h2>FUNCTIONS</h2>
<p>None of these functions are exported.</p> <h3>numeric_level</h3>
<p>Usage:</p>

<pre> my $num = Log::ger::Util::numeric_level($level);
</pre>
<p>If given a non-negative integer, will return the number as-is. Otherwise will convert the argument, assumed to be a string level, to the associated numeric level. Will die on failure.</p> <h3>string_level</h3>
<p>Usage:</p>

<pre> my $str_level = Log::ger::Util::string_level($level);
</pre>
<p>If given a known string level, will return the string as-is. Otherwise will convert the argument, assumed to be a number, to the associated string level. Will die on failure.</p> <h3>set_level</h3>
<p>Usage:</p>

<pre> Log::ger::Util::set_level($level);
</pre>
<p>Set log level to $level, which can be a string or numeric level. Will die on failure.</p> <h3>add_hook</h3> <h3>add_per_target_hook</h3> <h3>remove_hook</h3> <h3>remove_per_target_hook</h3> <h3>reset_hooks</h3> <h3>reset_per_target_hooks</h3> <h3>empty_hooks</h3> <h3>empty_per_target_hooks</h3> <h3>save_hooks</h3> <h3>save_per_target_hooks</h3> <h3>restore_hooks</h3> <h3>restore_per_target_hooks</h3> <h3>reinit_target</h3> <h3>reinit_all_targets</h3> <h3>set_plugin</h3> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
