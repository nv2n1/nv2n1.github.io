---
title: "Getopt::Complete::Args(3)"
name: "getopt-complete-args"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-complete-args/"
description: "Getopt::Complete::Args – a set of option/value pairs"
---

<p>Getopt::Complete::Args – a set of option/value pairs</p> <h2>VERSION</h2>
<p>This document describes Getopt::Complete::Args 0.26.</p> <h2>SYNOPSIS</h2>
<p>This is used internally by Getopt::Complete during compile.</p><p>A hand-built implementation might use the objects directly, and look like this:</p><pre><code> # process @ARGV...
 
 my $args = Getopt::Complete::Args-&gt;new(
    options =&gt; [                            # or pass a Getopt::Complete::Options directly                          
        'myfiles=s@' =&gt; 'f',
        'name'       =&gt; 'u',
        'age=n'      =&gt; undef,
        'fast!'      =&gt; undef,
        'color'      =&gt; ['red','blue','yellow'],
    ]
    argv =&gt; \@ARGV
 );
 $args-&gt;options-&gt;handle_shell_completion;   # support 'complete -F _getopt_complete myprogram'
 if (my @e = $args-&gt;errors) {
    for my $e (@e) {
        warn $e;
    }
    exit 1; 
 }
 # on to normal running of the program...
 for my $name ($args-&gt;option_names) {
    my $spec = $args-&gt;option_spec($name);
    my $value = $args-&gt;value($name);
    print "option $name has specification $spec and value $value\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class describes a set of option/value pairs, built from a Getopt::Complete::Options object and a list of command-line arguments (@ARGV).</p>
<p>This is the class of the $Getopt::Complete::ARGS object, and $ARGS alias created at compile time. It is also the source of the %ARGS hash injected into both of those namepaces at compile time.</p> <h2>METHODS</h2>
<dl> 
<dt>argv</dt> 
<dd>Returns the list of original command-line arguments.</dd> 
<dt>options</dt> 
<dd>Returns the Getopt::Complete::Options object which was used to parse the command-line.</dd> 
<dt>value($option_name)</dt> 
<dd>Returns the value for a given option name after parsing.</dd> 
<dt>bare_args</dt> 
<dd>Returns the bare arguments. The same as -&gt;value('&lt;&gt;')</dd> 
<dt>parent_sub_commands</dt> 
<dd>When using a tree of sub-commands, gives the list of sub-commands selected, in order to get to this point. The options and option/value pairs apply to just this particular sub-command. <p>The same as -&gt;value('&gt;').</p> <p>Distinct from -&gt;<b>sub_commands()</b>, which returns the list of next possible choices when drilling down.</p> </dd> 
<dt>option_spec($name)</dt> 
<dd>Returns the GetOptions specification for the parameter in question.</dd> 
<dt>completion_handler($name)</dt> 
<dd>Returns the arrayref or code ref which handles resolving valid completions.</dd> 
<dt>sub_commands</dt> 
<dd>The list of sub-commands which are options at this level of a command tree. <p>This is distinct from sub_command_path, which are the sub-commands which were chosen to get to this level in the tree.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Getopt::Complete, Getopt::Complete::Options, Getopt::Complete::Compgen</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Scott Smith and Washington University School of Medicine</p> <h2>AUTHORS</h2>
<p>Scott Smith (sakoht at cpan .org)</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
