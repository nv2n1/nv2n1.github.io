---
title: "POSIX::strftime::Compiler(3)"
name: "posix-strftime-compiler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix-strftime-compiler/"
description: "POSIX::strftime::Compiler – GNU C library compatible strftime for loggers and servers"
---

<p>POSIX::strftime::Compiler – GNU C library compatible strftime for loggers and servers</p> <h2>SYNOPSIS</h2>
<pre><code>    use POSIX::strftime::Compiler qw/strftime/;
    say strftime('%a, %d %b %Y %T %z',localtime):
    
    my $fmt = '%a, %d %b %Y %T %z';
    my $psc = POSIX::strftime::Compiler-&gt;new($fmt);
    say $psc-&gt;to_string(localtime);</code></pre><h2>DESCRIPTION</h2>
<p>POSIX::strftime::Compiler provides GNU C library compatible <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). But this module will not affected by the system locale. This feature is useful when you want to write loggers, servers and portable applications.</p>
<p>For generate same result strings on any locale, POSIX::strftime::Compiler wraps POSIX::strftime and converts some format characters to perl code</p> <h2>FUNCTION</h2>
<dl> 
<dt>strftime($fmt:String, @time)</dt> 
<dd>Generate formatted string from a format and time.  <pre>  my ($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) = localtime();
  strftime('%d/%b/%Y:%T %z',$sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst):
    </pre> <p>Compiled codes are stored in %POSIX::strftime::Compiler::STRFTIME. This function is not exported by default.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new($fmt)</dt> 
<dd>create instance of POSIX::strftime::Compiler</dd> 
<dt>to_string(@time)</dt> 
<dd>Generate formatted string from time.</dd>
</dl> <h2>FORMAT CHARACTERS</h2>
<p>POSIX::strftime::Compiler supports almost all characters that GNU <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) supports. But %E[cCxXyY] and %O[deHImMSuUVwWy] are not supported, just remove E and O prefix.</p> <h2>A RECOMMEND MODULE</h2>
<dl> 
<dt>Time::TZOffset</dt> 
<dd>If Time::TZOffset is available, P::s::Compiler use it for more faster time zone offset calculation. I strongly recommend you to install this if you use %z.</dd>
</dl> <h2>PERFORMANCE ISSUES ON WINDOWS</h2>
<p>Windows and Cygwin and some system may not support %z and %Z. For these system, POSIX::strftime::Compiler calculate time zone offset and find zone name. This is not fast. If you need performance on Windows and Cygwin, please install Time::TZOffset</p> <h2>SEE ALSO</h2>
<dl> 
<dt>POSIX::strftime::GNU</dt> 
<dd>POSIX::strftime::Compiler is built on POSIX::strftime::GNU::PP code</dd> 
<dt>POSIX</dt> 
 
<dt>Apache::LogFormat::Compiler</dt> 

</dl> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>Format specification is based on <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) manual page which is a part of the Linux man-pages project.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
