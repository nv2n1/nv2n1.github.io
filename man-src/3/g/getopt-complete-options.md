---
title: "Getopt::Complete::Options(3)"
name: "getopt-complete-options"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-complete-options/"
description: "Getopt::Complete::Options – a command-line options specification"
---

<p>Getopt::Complete::Options – a command-line options specification</p> <h2>VERSION</h2>
<p>This document describes Getopt::Complete 0.26</p> <h2>SYNOPSIS</h2>
<p>This is used internally by Getopt::Complete during compile.</p><pre><code> my $opts = Getopt::Complete::Options-&gt;new(
    'myfile=s' =&gt; 'f',
    'mydir=s@'  =&gt; 'd',
    '&lt;&gt;' =&gt; ['one','two','three']
 );
 $opts-&gt;option_names;
 # myfile mydir
 
 $opts-&gt;option_spec("mydir")
 # '=s@'
 
 $opts-&gt;option_handler("myfile")
 # 'f'
 
 $opts-&gt;option_handler("&lt;&gt;")
 # ['one','two','three'];
 $opts-&gt;handle_shell_completion;
 # if it detects it is talking to the shell completer, it will respond and then exit
 # this method is used by the above, then makes a Getopt::Complete::Args.
 ($text_typed,$option_name,$remainder_of_argv) = $self-&gt;parse_completion_request($comp_words,$comp_cword);</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are used to construct a Getop::Complete::Args from a list of command-line arguments. It specifies what options are available to the command line, helping to direct the parser.</p>
<p>It also specifies what values are valid for those options, and provides an API for access by the shell to do tab-completion.</p>
<p>The valid values list is also used by Getopt::Complete::Args to validate its option values, and produce the error list it generates.</p> <h2>SEE ALSO</h2>
<p>Getopt::Complete, Getopt::Complete::Args, Getopt::Complete;:Compgen</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Scott Smith and Washington University School of Medicine</p> <h2>AUTHORS</h2>
<p>Scott Smith (sakoht at cpan .org)</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
