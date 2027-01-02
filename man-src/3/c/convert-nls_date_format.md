---
title: "Convert::NLS_DATE_FORMAT(3)"
name: "convert-nls_date_format"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-nls_date_format/"
description: "Convert::NLS_DATE_FORMAT – Convert Oracle NLS_DATE_FORMAT <-> strftime Format Strings"
---

<p>Convert::NLS_DATE_FORMAT – Convert Oracle NLS_DATE_FORMAT &lt;-&gt; strftime Format Strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Convert::NLS_DATE_FORMAT qw(oracle2posix posix2oracle);
  my $strptime = oracle2posix($NLS_DATE_FORMAT);
  $NLS_DATE_FORMAT = posix2oracle($strftime);</code></pre><h2>DESCRIPTION</h2>
<p>Convert Oracle's NLS_DATE_FORMAT string into a strptime format string, or the reverse.</p> <h3>Functions</h3>
<dl> 
<dt>oracle2posix</dt> 
<dd>Takes an Oracle NLS_DATE_FORMAT string and converts it into formatting string compatible with &quot;strftime&quot; or &quot;strptime&quot;.  <pre>  my $format = oracle2posix('YYYY-MM-DD HH24:MI:SS'); # '%Y-%m-%d %H:%M:%S'
    </pre> <p>Character sequences that should not be translated may be enclosed within double quotes, as specified in the Oracle documentation.</p>  <pre>  my $format = oracle2posix('YYYY-MM-DD&quot;T&quot;HH24:MI:SS'); # '%Y-%m-%dT%H:%M:%S'
    </pre> </dd> 
<dt>posix2oracle</dt> 
<dd>Takes a &quot;strftime&quot; or &quot;strptime&quot; formatting string and converts it into an Oracle NLS_DATE_FORMAT string. <i>It is possible to create strings</i> <i>which Oracle will not accept as valid NLS_DATE_FORMAT strings.</i>  <pre>  my $format = posix2oracle('%Y-%m-%d %H:%M:%S'); # 'YYYY-MM-DD HH24:MI:SS'
    </pre> </dd>
</dl> <h3>EXPORT</h3>
<p>None by default. &quot;oracle2posix&quot; and &quot;posix2oracle&quot; when asked.</p> <h2>SEE ALSO</h2>
<p>DateTime::Format::Oracle.</p> <h2>AUTHOR</h2>
<p>Nathan Gray, &lt;kolibrie@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2006, 2011, 2012, 2016 Nathan Gray</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
