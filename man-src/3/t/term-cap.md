---
title: "Term::Cap(3)"
name: "term-cap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-cap/"
description: "Term::Cap – Perl termcap interface"
---

<p>Term::Cap – Perl termcap interface</p> <h2>SYNOPSIS</h2>
<pre><code>    require Term::Cap;
    $terminal = Term::Cap-&gt;Tgetent({ TERM =&gt; undef, OSPEED =&gt; $ospeed });
    $terminal-&gt;Trequire(qw/ce ku kd/);
    $terminal-&gt;Tgoto('cm', $col, $row, $FH);
    $terminal-&gt;Tputs('dl', $count, $FH);
    $terminal-&gt;Tpad($string, $count, $FH);</code></pre><h2>DESCRIPTION</h2>
<p>These are low-level functions to extract and use capabilities from a terminal capability (termcap) database.</p>
<p>More information on the terminal capabilities will be found in the termcap manpage on most Unix-like systems.</p> <h3>METHODS</h3>
<p>The output strings for <b>Tputs</b> are cached for counts of 1 for performance. <b>Tgoto</b> and <b>Tpad</b> do not cache. &quot;$self-&gt;{_xx}&quot; is the raw termcap data and &quot;$self-&gt;{xx}&quot; is the cached version.</p>

<pre>    print $terminal-&gt;Tpad($self-&gt;{_xx}, 1);
</pre>
<p><b>Tgoto</b>, <b>Tputs</b>, and <b>Tpad</b> return the string and will also output the string to $FH if specified.</p>
<dl> 
<dt><b>Tgetent</b></dt> 
<dd>Returns a blessed object reference which the user can then use to send the control strings to the terminal using <b>Tputs</b> and <b>Tgoto</b>. <p>The function extracts the entry of the specified terminal type <i>TERM</i> (defaults to the environment variable <i>TERM</i>) from the database.</p> <p>It will look in the environment for a <i>TERMCAP</i> variable. If found, and the value does not begin with a slash, and the terminal type name is the same as the environment string <i>TERM</i>, the <i>TERMCAP</i> string is used instead of reading a termcap file. If it does begin with a slash, the string is used as a path name of the termcap file to search. If <i>TERMCAP</i> does not begin with a slash and name is different from <i>TERM</i>, <b>Tgetent</b> searches the files <i>$HOME</i><i>/.termcap</i>, <i>/etc/termcap</i>, and <i>/usr/share/misc/termcap</i>, in that order, unless the environment variable <i>TERMPATH</i> exists, in which case it specifies a list of file pathnames (separated by spaces or colons) to be searched <b>instead</b>. Whenever multiple files are searched and a tc field occurs in the requested entry, the entry it names must be found in the same file or one of the succeeding files. If there is a &quot;:tc=...:&quot; in the <i>TERMCAP</i> environment variable string it will continue the search in the files as above.</p> <p>The extracted termcap entry is available in the object as &quot;$self-&gt;{TERMCAP}&quot;.</p> <p>It takes a hash reference as an argument with two optional keys:</p> </dd>
</dl> <dl> 
<dt>OSPEED</dt> 
<dd>The terminal output bit rate (often mistakenly called the baud rate) for this terminal - if not set a warning will be generated and it will be defaulted to 9600. <i>OSPEED</i> can be specified as either a POSIX termios/SYSV termio speeds (where 9600 equals 9600) or an old DSD-style speed ( where 13 equals 9600).</dd> 
<dt>TERM</dt> 
<dd>The terminal type whose termcap entry will be used - if not supplied it will default to $ENV{TERM}: if that is not set then <b>Tgetent</b> will croak.</dd>
</dl> <p>It calls &quot;croak&quot; on failure.</p> <dl> 
<dt><b>Tpad</b></dt> 
<dd>Outputs a literal string with appropriate padding for the current terminal. <p>It takes three arguments:</p> </dd>
</dl> <dl> 
<dt><b>$string</b><b></b></dt> 
<dd>The literal string to be output. If it starts with a number and an optional '*' then the padding will be increased by an amount relative to this number, if the '*' is present then this amount will be multiplied by $cnt. This part of $string is removed before output/</dd> 
<dt><b>$cnt</b><b></b></dt> 
<dd>Will be used to modify the padding applied to string as described above.</dd> 
<dt><b>$FH</b><b></b></dt> 
<dd>An optional filehandle (or IO::Handle ) that output will be printed to.</dd>
</dl> <p>The padded $string is returned.</p> <dl> 
<dt><b>Tputs</b></dt> 
<dd>Output the string for the given capability padded as appropriate without any parameter substitution. <p>It takes three arguments:</p> </dd>
</dl> <dl> 
<dt><b>$cap</b><b></b></dt> 
<dd>The capability whose string is to be output.</dd> 
<dt><b>$cnt</b><b></b></dt> 
<dd>A count passed to Tpad to modify the padding applied to the output string. If $cnt is zero or one then the resulting string will be cached.</dd> 
<dt><b>$FH</b><b></b></dt> 
<dd>An optional filehandle (or IO::Handle ) that output will be printed to.</dd>
</dl> <p>The appropriate string for the capability will be returned.</p> <dl> 
<dt><b>Tgoto</b></dt> 
<dd><b>Tgoto</b> decodes a cursor addressing string with the given parameters. <p>There are four arguments:</p> </dd>
</dl> <dl> 
<dt><b>$cap</b><b></b></dt> 
<dd>The name of the capability to be output.</dd> 
<dt><b>$col</b><b></b></dt> 
<dd>The first value to be substituted in the output string ( usually the column in a cursor addressing capability )</dd> 
<dt><b>$row</b><b></b></dt> 
<dd>The second value to be substituted in the output string (usually the row in cursor addressing capabilities)</dd> 
<dt><b>$FH</b><b></b></dt> 
<dd>An optional filehandle (or IO::Handle ) to which the output string will be printed.</dd>
</dl> <p>Substitutions are made with $col and $row in the output string with the following <b>sprintf()</b> line formats:</p>

<pre> %%   output `%'
 %d   output value as in printf %d
 %2   output value as in printf %2d
 %3   output value as in printf %3d
 %.   output value as in printf %c
 %+x  add x to value, then do %.
 %&gt;xy if value &gt; x then add y, no output
 %r   reverse order of two parameters, no output
 %i   increment by one, no output
 %B   BCD (16*(value/10)) + (value%10), no output
 %n   exclusive-or all parameters with 0140 (Datamedia 2500)
 %D   Reverse coding (value - 2*(value%16)), no output (Delta Data)
</pre>
<p>The output string will be returned.</p> <dl> 
<dt><b>Trequire</b></dt> 
<dd>Takes a list of capabilities as an argument and will croak if one is not found.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    use Term::Cap;
    # Get terminal output speed
    require POSIX;
    my $termios = POSIX::Termios-&gt;new;
    $termios-&gt;getattr;
    my $ospeed = $termios-&gt;getospeed;
    # Old-style ioctl code to get ospeed:
    #     require 'ioctl.pl';
    #     ioctl(TTY,$TIOCGETP,$sgtty);
    #     ($ispeed,$ospeed) = unpack('cc',$sgtty);
    # allocate and initialize a terminal structure
    my $terminal = Term::Cap-&gt;Tgetent({ TERM =&gt; undef, OSPEED =&gt; $ospeed });
    # require certain capabilities to be available
    $terminal-&gt;Trequire(qw/ce ku kd/);
    # Output Routines, if $FH is undefined these just return the string
    # Tgoto does the % expansion stuff with the given args
    $terminal-&gt;Tgoto('cm', $col, $row, $FH);
    # Tputs doesn't do any % expansion.
    $terminal-&gt;Tputs('dl', $count = 1, $FH);
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-2015 (c) perl5 porters.</p>
<p>This software is free software and can be modified and distributed under the same terms as Perl itself.</p>
<p>Please see the file README in the Perl source distribution for details of the Perl license.</p> <h2>AUTHOR</h2>
<p>This module is part of the core Perl distribution and is also maintained for CPAN by Jonathan Stowe &lt;jns@gellyfish.co.uk&gt;.</p>
<p>The code is hosted on Github: https://github.com/jonathanstowe/Term-Cap please feel free to fork, submit patches etc, etc there.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5)</p>
