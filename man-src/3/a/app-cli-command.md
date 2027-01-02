---
title: "App::CLI::Command(3)"
name: "app-cli-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cli-command/"
description: "App::CLI::Command – Base class for App::CLI commands"
---

<p>App::CLI::Command – Base class for App::CLI commands</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::List;
    use base qw(App::CLI::Command);
    use constant options =&gt; (
        'verbose'   =&gt; 'verbose',
        'n|name=s'  =&gt; 'name',
    );
    sub run {
        my ( $self, $arg ) = @_;
        print "verbose" if $self-&gt;{verbose};
        my $name = $self-&gt;{name}; # get arg following long option --name
        # any thing your want this command do
    }
    # See App::CLI for information of how to invoke (sub)command.</code></pre><h2>DESCRIPTION</h2>
<p><i></i><b><i>subcommand()</i></b><i></i></p>

<pre>    return old genre subcommand of $self;
</pre>
<p><i></i><b><i>cascading()</i></b><i></i></p>
<p>return instance of cascading subcommand invoked if it was listed in your constant subcommands.</p>
<p><i></i><b><i>cascadable()</i></b><i></i></p>
<p>return package name of subcommand if the subcommand invoked is in you constant subcommands</p>
<p>otherwise, return undef</p>
<p><i>brief_usage ($file)</i></p>
<p>Display an one-line brief usage of the command object. Optionally, a file could be given to extract the usage from the POD.</p>
<p><i>usage ($want_detail)</i></p>
<p>Display usage. If $want_detail is true, the &quot;DESCRIPTION&quot; section is displayed as well.</p>
<p><i>loc_text </i><i>$text</i><i></i></p>
<p>Localizes the body of (formatted) text in $text, and returns the localized version.</p>
<p><i>filename</i></p>
<p>Return the filename for the command module.</p> <h2>SEE ALSO</h2>
<p>App::CLI Getopt::Long</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt; Cornelius Lin &lt;cornelius.howl@gmail.com&gt; shelling &lt;navyblueshellingford@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2006 by Chia-liang Kao &lt;clkao@clkao.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
