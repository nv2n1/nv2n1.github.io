---
title: "Perl::PrereqScanner::NotQuiteLite::Context(3)"
name: "perl-prereqscanner-notquitelite-context"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner-notquitelite-context/"
description: "Perl::PrereqScanner::NotQuiteLite::Context"
---

<p>Perl::PrereqScanner::NotQuiteLite::Context</p> <h2>DESCRIPTION</h2>
<p>This is typically used to keep callbacks, an eval state, and found prerequisites for a processing file.</p> <h2>METHODS</h2> <h3>add</h3>
<pre>  $c-&gt;add($module);
  $c-&gt;add($module =&gt; $minimum_version);
</pre>
<p>adds a module with/without a minimum version as a requirement or a suggestion, depending on the eval state. You can add a module with different versions as many times as you wish. The actual minimum version for the module is calculated inside (by CPAN::Meta::Requirements).</p> <h3>register_keyword_parser, remove_keyword_parser, register_method_parser, register_sub_parser</h3>
<pre>  $c-&gt;register_keyword_parser(
    'func_name',
    [$parser_class, 'parser_for_the_func', $used_module],
  );
  $c-&gt;remove_keyword_parser('func_name');
  $c-&gt;register_method_parser(
    'method_name',
    [$parser_class, 'parser_for_the_method', $used_module],
  );
</pre>
<p>If you find a module that can export a loader function is actually &quot;use&quot;d (such as Moose that can export an &quot;extends&quot; function that will load a module internally), you might also register the loader function as a custom keyword dynamically so that the scanner can also run a callback for the function to parse its argument tokens.</p>
<p>You can also remove the keyword when you find the module is &quot;no&quot;ed (and when the module supports &quot;unimport&quot;).</p>
<p>You can also register a method callback on the fly (but you can't remove it).</p>
<p>If you always want to check some functions/methods when you load a plugin, just register them using a &quot;register&quot; method in the plugin.</p> <h3>requires</h3>
<p>returns a CPAN::Meta::Requirements object for requirements.</p> <h3>suggests</h3>
<p>returns a CPAN::Meta::Requirements object for suggestions (requirements in &quot;eval&quot;s), or undef when it is not expected to parse tokens in &quot;eval&quot;.</p> <h2>METHODS MOSTLY FOR INTERNAL USE</h2> <h3>new</h3>
<p>creates an instance. You usually don't need to call this because it's automatically created in the scanner.</p> <h3>has_callbacks, has_callback_for, run_callback_for</h3>
<pre>  next unless $c-&gt;has_callbacks('use');
  next unless $c-&gt;has_callbacks_for('use', 'base');
  $c-&gt;run_callbacks_for('use', 'base', $tokens);
</pre>
<p>&quot;has_callbacks&quot; returns true if a callback for &quot;use&quot;, &quot;no&quot;, &quot;keyword&quot;, or &quot;method&quot; is registered. &quot;has_callbacks_for&quot; returns true if a callback for the module/keyword/method is registered. &quot;run_callbacks_for&quot; is to run the callback.</p> <h3>has_added</h3>
<p>returns true if a module has already been added as a requirement or a suggestion. Only useful for the ::UniversalVersion plugin.</p> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Kenichi Ishigaki.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
