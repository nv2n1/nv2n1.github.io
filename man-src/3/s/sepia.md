---
title: "Sepia(3)"
name: "sepia"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sepia/"
description: "Sepia – Simple Emacs-Perl Interface"
---

<p>Sepia – Simple Emacs-Perl Interface</p> <h2>SYNOPSIS</h2>
<p>From inside Emacs:</p><pre><code>   M-x load-library RET sepia RET
   M-x sepia-repl RET</code></pre><p>At the prompt in the "*sepia-repl*" buffer:</p><pre><code>   main @&gt; ,help</code></pre><p>For more information, please see Sepia.html or sepia.info, which come with the distribution.</p><h2>DESCRIPTION</h2>
<p>Sepia is a set of features to make Emacs a better tool for Perl development. This package contains the Perl side of the implementation, including all user-serviceable parts (for the cross-referencing facility see Sepia::Xref). This document is aimed as Sepia developers; for user documentation, see Sepia.html or sepia.info.</p>
<p>Though not intended to be used independent of the Emacs interface, the Sepia module's functionality can be used through a rough procedural interface.</p> <h3>Hooks</h3>
<p>Like Emacs, Sepia's behavior can be modified by placing functions on various hooks (arrays). Hooks can be manipulated by the following functions:</p>
<dl> 
<dt>&quot;add_hook(@hook, @functions)&quot; -- Add @functions to @hook.</dt> 
 
<dt>&quot;remove_hook(@hook, @functions)&quot; -- Remove named @functions from @hook.</dt> 
 
<dt>run_hook(@hook) -- Run the functions on the named hook.</dt> 
<dd>Each function is called with no arguments in an eval {} block, and its return value is ignored.</dd>
</dl>
<p>Sepia currently defines the following hooks:</p>
<dl> 
<dt>@PRE_PROMPT -- Called immediately before the prompt is printed.</dt> 
 
<dt>@PRE_EVAL -- Called immediately before evaluating user input.</dt> 
 
<dt>@POST_EVAL -- Called immediately after evaluating user input.</dt> 

</dl> <h3>Completion</h3>
<p>Sepia tries hard to come up with a list of completions.</p>
<dl> 
<dt>&quot;$re = _apropos_re($pat)&quot;</dt> 
<dd>Create a completion expression from user input.</dd> 
<dt>&quot;$val = filter_untyped&quot;</dt> 
<dd>Return true if $_ is the name of a sub, file handle, or package.</dd> 
<dt>&quot;$val = filter_typed $type&quot;</dt> 
<dd>Return true if $_ is the name of something of $type, which should be either a glob slot name (e.g. SCALAR) or the special value &quot;VARIABLE&quot;, meaning an array, hash, or scalar.</dd> 
<dt>&quot;$re_out = maybe_icase $re_in&quot;</dt> 
<dd>Make $re_in case-insensitive if it looks like it should be.</dd> 
<dt>&quot;@res = all_abbrev_completions $pattern&quot;</dt> 
<dd>Find all &quot;abbreviated completions&quot; for $pattern.</dd> 
<dt>&quot;@res = filter_exact_prefix @names&quot;</dt> 
<dd>Filter exact matches so that e.g. &quot;A::x&quot; completes to &quot;A::xx&quot; when both &quot;Ay::xx&quot; and &quot;A::xx&quot; exist.</dd> 
<dt>&quot;@res = lexical_completions $type, $str, $sub&quot;</dt> 
<dd>Find lexicals of $sub (or a parent lexical environment) of type $type matching $str.</dd> 
<dt>&quot;@compls = completions($string [, $type [, $sub ] ])&quot;</dt> 
<dd>Find a list of completions for $string with glob type $type, which may be &quot;SCALAR&quot;, &quot;HASH&quot;, &quot;ARRAY&quot;, &quot;CODE&quot;, &quot;IO&quot;, or the special value &quot;VARIABLE&quot;, which means either scalar, hash, or array. Completion operates on word subparts separated by [:_], so e.g. &quot;S:m_w&quot; completes to &quot;Sepia::my_walksymtable&quot;. If $sub is given, also consider its lexical variables.</dd> 
<dt>&quot;@compls = method_completions($expr, $string [,$eval])&quot;</dt> 
<dd>Complete among methods on the object returned by $expr. The $eval argument, if present, is a function used to do the evaluation; the default is &quot;eval&quot;, but for example the Sepia REPL uses &quot;Sepia::repl_eval&quot;. <b>Warning</b>: Since it has to evaluate $expr, method completion can be extremely problematic. Use with care.</dd> 
<dt>&quot;@matches = apropos($name [, $is_regex])&quot;</dt> 
<dd>Search for function $name, either in all packages or, if $name is qualified, only in one package. If $is_regex is true, the non-package part of $name is a regular expression.</dd>
</dl> <h3>Module information</h3>
<dl> 
<dt>&quot;@names = mod_subs($pack)&quot;</dt> 
<dd>Find subs in package $pack.</dd> 
<dt>&quot;@decls = mod_decls($pack)&quot;</dt> 
<dd>Generate a list of declarations for all subroutines in package $pack.</dd> 
<dt>&quot;$info = module_info($module, $type)&quot;</dt> 
<dd>Emacs-called function to get module information.</dd> 
<dt>&quot;$file = mod_file($mod)&quot;</dt> 
<dd>Find the likely file owner for module $mod.</dd> 
<dt>&quot;@mods = package_list&quot;</dt> 
<dd>Gather a list of all distributions on the system.</dd> 
<dt>&quot;@mods = module_list&quot;</dt> 
<dd>Gather a list of all packages (.pm files, really) installed on the system, grouped by distribution. XXX UNUSED</dd> 
<dt>&quot;@paths = file_list $module&quot;</dt> 
<dd>List the absolute paths of all files (except man pages) installed by $module.</dd> 
<dt>&quot;@mods = doc_list&quot;</dt> 
<dd>Gather a list of all documented packages (.?pm files, really) installed on the system, grouped by distribution. XXX UNUSED</dd>
</dl> <h3>Miscellaneous functions</h3>
<dl> 
<dt>&quot;$v = core_version($module)&quot;</dt> 
 
<dt>&quot;[$file, $line, $name] = location($name)&quot;</dt> 
<dd>Return a [file, line, name] triple for function $name.</dd> 
<dt>lexicals($subname)</dt> 
<dd>Return a list of $subname's lexical variables. Note that this includes all nested scopes -- I don't know if or how Perl distinguishes inner blocks.</dd> 
<dt>&quot;$lisp = tolisp($perl)&quot;</dt> 
<dd>Convert a Perl scalar to some ELisp equivalent.</dd> 
<dt>printer(\@res)</dt> 
<dd>Print @res appropriately on the current filehandle. If $ISEVAL is true, use terse format. Otherwise, use human-readable format, which can use either Data::Dumper, YAML, or Data::Dump.</dd> 
<dt>prompt() -- Print the REPL prompt.</dt> 
 
<dt>&quot;$flowed = flow($width, $text)&quot; -- Flow $text to at most $width columns.</dt> 

</dl> <h3>Persistence</h3>
<dl> 
<dt>&quot;load \@keyvals&quot; -- Load persisted data in @keyvals.</dt> 
 
<dt>&quot;$ok = saveable $name&quot; -- Return whether $name is saveable.</dt> 
<dd>Saving certain magic variables leads to badness, so we avoid them.</dd> 
<dt>&quot;\@kvs = save $re&quot; -- Return a list of name/value pairs to save.</dt> 

</dl> <h3>REPL shortcuts</h3>
<p>The function implementing built-in REPL shortcut &quot;,X&quot; is named &quot;repl_X&quot;.</p>
<dl> 
<dt>&quot;define_shortcut $name, $sub [, $doc [, $shortdoc]]&quot;</dt> 
<dd>Define $name as a shortcut for function $sub.</dd> 
<dt>&quot;alias_shortcut $new, $old&quot;</dt> 
<dd>Alias $new to do the same as $old.</dd> 
<dt>define_shortcuts()</dt> 
<dd>Define the default REPL shortcuts.</dd> 
<dt>repl_strict([$value])</dt> 
<dd>Toggle strict mode. Requires PadWalker and Devel::LexAlias.</dd> 
<dt>repl_time([$value])</dt> 
<dd>Toggle command timing.</dd> 
<dt>&quot;who($package [, $re])&quot;</dt> 
<dd>List variables and functions in $package matching $re, or all variables if $re is absent.</dd> 
<dt>&quot;$text = columnate(@items)&quot;</dt> 
<dd>Format @items in columns such that they fit within $ENV{COLUMNS} columns.</dd> 
<dt>&quot;@m = methods($package [, $qualified])&quot;</dt> 
<dd>List method names in $package and its parents. If $qualified, return full &quot;CLASS::NAME&quot; rather than just &quot;NAME.&quot;</dd> 
<dt>sig_warn($warning)</dt> 
<dd>Collect $warning for later printing.</dd> 
<dt>print_warnings()</dt> 
<dd>Print and clear accumulated warnings.</dd> 
<dt>repl()</dt> 
<dd>Execute a command interpreter on standard input and standard output. If you want to use different descriptors, localize them before calling repl(). The prompt has a few bells and whistles, including:</dd>
</dl> <dl> 
<dt>Obviously-incomplete lines are treated as multiline input (press 'return' twice or 'C-c' to discard).</dt> 
 
<dt>&quot;die&quot; is overridden to enter a debugging repl at the point &quot;die&quot; is called.</dt> 

</dl> <p>Behavior is controlled in part through the following package-globals:</p>
<dl> 
<dt>$PACKAGE -- evaluation package</dt> 
 
<dt>$PRINTER -- result printer (default: dumper)</dt> 
 
<dt>$PS1 -- the default prompt</dt> 
 
<dt>$STRICT -- whether 'use strict' is applied to input</dt> 
 
<dt>$WANTARRAY -- evaluation context</dt> 
 
<dt>$COLUMNATE -- format some output nicely (default = 1)</dt> 
<dd>Format some values nicely, independent of $PRINTER. Currently, this displays arrays of scalars as columns.</dd> 
<dt>$REPL_LEVEL -- level of recursive <b>repl()</b> calls</dt> 
<dd>If zero, then initialization takes place.</dd> 
<dt>%REPL -- maps shortcut names to handlers</dt> 
 
<dt>%REPL_DOC -- maps shortcut names to documentation</dt> 
 
<dt>%REPL_SHORT -- maps shortcut names to brief usage</dt> 

</dl>  <h3>Module browsing</h3>
<dl> 
<dt>&quot;$status = html_module_list([$file [, $prefix]])&quot;</dt> 
<dd>Generate an HTML list of installed modules, looking inside of packages. If $prefix is missing, uses &quot;about://perldoc/&quot;. If $file is given, write the result to $file; otherwise, return it as a string.</dd> 
<dt>&quot;$status = html_package_list([$file [, $prefix]])&quot;</dt> 
<dd>Generate an HTML list of installed top-level modules, without looking inside of packages. If $prefix is missing, uses &quot;about://perldoc/&quot;. $file is the same as for &quot;html_module_list&quot;.</dd>
</dl> <h2>TODO</h2>
<p>See the README file included with the distribution.</p> <h2>SEE ALSO</h2>
<p>Sepia's public GIT repository is located at &lt;http://repo.or.cz/w/sepia.git&gt;.</p>
<p>There are several modules for Perl development in Emacs on CPAN, including Devel::PerlySense and PDE. For a complete list, see &lt;http://emacswiki.org/cgi-bin/wiki/PerlLanguage&gt;.</p> <h2>AUTHOR</h2>
<p>Sean O'Rourke, &lt;seano@cpan.org&gt;</p>
<p>Bug reports welcome, patches even more welcome.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2011 Sean O'Rourke. All rights reserved, some wrongs reversed. This module is distributed under the same terms as Perl itself.</p>
