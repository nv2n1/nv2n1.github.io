---
title: "DateTime::Format::Mail(3)"
name: "datetime-format-mail"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-mail/"
description: "DateTime::Format::Mail – Convert between DateTime and RFC2822/822 formats"
---

<p>DateTime::Format::Mail – Convert between DateTime and RFC2822/822 formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::Mail;
    # From RFC2822 via class method:
    my $datetime = DateTime::Format::Mail-&gt;parse_datetime(
        "Sat, 29 Mar 2003 22:11:18 -0800"
    );
    print $datetime-&gt;ymd('.'); # "2003.03.29"
    #  or via an object
    
    my $pf = DateTime::Format::Mail-&gt;new();
    print $pf-&gt;parse_datetime(
        "Fri, 23 Nov 2001 21:57:24 -0600"
    )-&gt;ymd; # "2001-11-23"
    # Back to RFC2822 date
    
    use DateTime;
    my $dt = DateTime-&gt;new(
        year =&gt; 1979, month =&gt; 7, day =&gt; 16,
        hour =&gt; 16, minute =&gt; 45, second =&gt; 20,
        time_zone =&gt; "Australia/Sydney"
    );
    my $str = DateTime::Format::Mail-&gt;format_datetime( $dt );
    print $str; # "Mon, 16 Jul 1979 16:45:20 +1000"
    # or via an object
    $str = $pf-&gt;format_datetime( $dt );
    print $str; # "Mon, 16 Jul 1979 16:45:20 +1000"</code></pre><h2>DESCRIPTION</h2>
<p>RFCs 2822 and 822 specify date formats to be used by email. This module parses and emits such dates.</p>
<p>RFC2822 (April 2001) introduces a slightly different format of date than that used by RFC822 (August 1982). The main correction is that the preferred format is more limited, and thus easier to parse programmatically.</p>
<p>Despite the ease of generating and parsing perfectly valid RFC822 and RFC2822 people still get it wrong. So this module provides four things for those handling mail dates:</p>
<dl> 
<dt>1.</dt> 
<dd>A strict parser that will only accept RFC2822 dates, so you can see where you're right.</dd> 
<dt>2.</dt> 
<dd>A strict formatter, so you can generate the right stuff to begin with.</dd> 
<dt>3.</dt> 
<dd>A <i>loose</i> parser, so you can take the misbegotten output from other programs and turn it into something useful. This includes various minor errors as well as some somewhat more bizarre mistakes. The file <i>t/sample_dates</i> in this module's distribution should give you an idea of what's valid, while <i>t/invalid.t</i> should do the same for what's not. Those regarded as invalid are just a bit <b>too</b> strange to allow.</dd> 
<dt>4.</dt> 
<dd>Interoperation with the rest of the DateTime suite. These are a collection of modules to handle dates in a modern and accurate fashion. In particular, they make it trivial to parse, manipulate and then format dates. Shifting timezones is a doddle, and converting between formats is a cinch.</dd>
</dl>
<p>As a future direction, I'm contemplating an even stricter parser that will only accept dates with no obsolete elements.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<p>Creates a new &quot;DateTime::Format::Mail&quot; instance. This is generally not required for simple operations. If you wish to use a different parsing style from the default, strict, parser then you'll need to create an object.</p>

<pre>   my $parser = DateTime::Format::Mail-&gt;new()
   my $copy = $parser-&gt;new();
</pre>
<p>If called on an existing object then it clones the object.</p>
<p>It has two optional named parameters.</p>
<ul> <li>&quot;loose&quot; should be a true value if you want a loose parser, else either don't specify it or give it a false value.</li> <li>&quot;year_cutoff&quot; should be an integer greater than or equal to zero specifying the cutoff year. See &quot;set_year_cutoff&quot; for details.</li>
</ul>

<pre>    my $loose = DateTime::Format::Mail-&gt;new( loose =&gt; 1 );
    my $post_2049 = DateTime::Format::Mail-&gt;new(
        year_cutoff =&gt; 60
    );
</pre> <h3>clone</h3>
<p>For those who prefer to explicitly clone via a method called &quot;clone()&quot;. If called as a class method it will die.</p>

<pre>   my $clone = $original-&gt;clone();
</pre> <h2>PARSING METHODS</h2>
<p>These methods work on either our objects or as class methods.</p> <h3>loose, strict</h3>
<p>These methods set the parsing strictness.</p>

<pre>    my $parser = DateTime::Format::Mail-&gt;new;
    $parser-&gt;loose;
    $parser-&gt;strict; # (the default)
    my $p = DateTime::Format::Mail-&gt;new-&gt;loose;
</pre> <h3>parse_datetime</h3>
<p>Given an RFC2822 or 822 datetime string, return a &quot;DateTime&quot; object representing that date and time. Unparseable strings will cause the method to die.</p>
<p>See the synopsis for examples.</p> <h3>set_year_cutoff</h3>
<p>Two digit years are treated as valid in the loose translation and are translated up to a 19xx or 20xx figure. By default, following the specification of RFC2822, if the year is greater than '49', it's treated as being in the 20th century (19xx). If lower, or equal, then the 21st (20xx). That is, 50 becomes 1950 while 49 is 2049.</p>
<p>&quot;set_year_cutoff()&quot; allows you to modify this behaviour by specifying a different cutoff.</p>
<p>The return value is the object itself.</p>

<pre>    $parser-&gt;set_year_cutoff( 60 );
</pre> <h3>year_cutoff</h3>
<p>Returns the current cutoff. Can be used as either a class or object method.</p>

<pre>    my $cutoff = $parser-&gt;set_year_cutoff;
</pre> <h3>default_cutoff</h3>
<p>Returns the default cutoff. A useful method to override for subclasses.</p>

<pre>    my $default = $parser-&gt;default_cutoff;
</pre> <h3>fix_year</h3>
<p>Takes a year and returns it normalized.</p>

<pre>   my $fixed = $parser-&gt;fix_year( 3 );
</pre> <h2>FORMATTING METHODS</h2> <h3>format_datetime</h3>
<p>Given a &quot;DateTime&quot; object, return it as an RFC2822 compliant string.</p>

<pre>    use DateTime;
    use DateTime::Format::Mail;
    my $dt = DateTime-&gt;new(
        year =&gt; 1979, month =&gt; 7, day =&gt; 16, time_zone =&gt; 'UTC'
    );
    my $mail = DateTime::Format::Mail-&gt;format_datetime( $dt );
    print $mail, &quot;\n&quot;;
    # or via an object
    my $formatter = DateTime::Format::Mail-&gt;new();
    my $rfcdate = $formatter-&gt;format_datetime( $dt );
    print $rfcdate, &quot;\n&quot;;
</pre> <h2>THANKS FROM SPOON</h2>
<p>Dave Rolsky (DROLSKY) for kickstarting the DateTime project.</p>
<p>Roderick A. Anderson for noting where the documentation was incomplete in places.</p>
<p>Joshua Hoblitt (JHOBLITT) for inspiring me to check what the standard said about interpreting two digit years.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See &lt;http://datetime.perl.org/mailing_list.html&gt; for more details.</p>
<p>Alternatively, log them via the CPAN RT system via the web or email:</p>

<pre>    http://rt.cpan.org/NoAuth/ReportBug.html?Queue=DateTime-Format-Mail
    bug-datetime-format-mail@rt.cpan.org
</pre>
<p>This makes it much easier for me to track things and thus means your problem is less likely to be neglected.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright © Iain Truskett, 2003. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the licences can be found in the <i>LICENSE</i> file included with this module, or in perlartistic and perlgpl in Perl 5.8.1 or later.</p> <h2>AUTHORS</h2>
<p>Originally written by Iain Truskett &lt;spoon@cpan.org&gt;, who died on December 29, 2003.</p>
<p>Maintained by Dave Rolsky &lt;autarch@urth.org&gt; from 2003 to 2013.</p>
<p>Maintained by Philippe Bruhat (BooK) &lt;book@cpan.org&gt; since 2014.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>&lt;http://datetime.perl.org/&gt;</p>
<p>perl, DateTime</p>
<p>RFCs 2822 and 822.</p>
