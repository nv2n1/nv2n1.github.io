---
title: "DateTime::Format::Builder::Tutorial(3)"
name: "datetime-format-builder-tutorial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-tutorial/"
description: "DateTime::Format::Builder::Tutorial – Quick class on using Builder"
---

<p>DateTime::Format::Builder::Tutorial – Quick class on using Builder</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>CREATING A CLASS</h2>
<p>As most people who are writing modules know, you start a package with a package declaration and some indication of module version:</p>

<pre>    package DateTime::Format::ICal; our $VERSION = '0.04';
</pre>
<p>After that, you call Builder with some options. There are only a few (detailed later). Right now, we're only interested in <i>parsers</i>.</p>

<pre>    use DateTime::Format::Builder ( parsers =&gt; {...} );
</pre>
<p>The <i>parsers</i> option takes a reference to a hash of method names and specifications:</p>

<pre>    parsers =&gt; {
            parse_datetime =&gt; ... ,
            parse_datetime_with_timezone =&gt; ... ,
            ...
        }
</pre>
<p>Builder will create methods in your class, each method being a parser that follows the given specifications. It is <b>strongly</b> recommended that one method is called <i>parse_datetime</i>, be it a Builder created method or one of your own.</p>
<p>In addition to creating any of the parser methods it also creates a &quot;new&quot; method that can instantiate (or clone) objects of this class. This behaviour can be modified with the <i>constructor</i> option, but we don't need to know that yet.</p>
<p>Each value corresponding to a method name in the parsers list is either a single specification, or a list of specifications. We'll start with the simple case.</p>

<pre>    parse_briefdate =&gt; { params =&gt; [qw( year month day )], regex =&gt;
        qr/^(\d\d\d\d)(\d\d)(\d\d)$/, },
</pre>
<p>This will result in a method named <i>parse_briefdate</i> which will take strings in the form 20040716 and return DateTime objects representing that date. A user of the class might write:</p>

<pre>    use DateTime::Format::ICal;
    my $date = '19790716';
    my $dt   = DateTime::Format::ICal-&gt;parse_briefdate($date);
    print &quot;My birth month is &quot;, $dt-&gt;month_name, &quot;\n&quot;;
</pre>
<p>The &quot;regex&quot; is applied to the input string, and if it matches, then $1, $2, ... are mapped to the <i>params</i> given and handed to &quot;DateTime-&gt;new&quot;. Essentially:</p>

<pre>    my $rv = DateTime-&gt;new( year =&gt; $1, month =&gt; $2, day =&gt; $3 );
</pre>
<p>There are more complicated things one can do within a single specification, but we'll cover those later.</p>
<p>Often, you'll want a method to be able to take one string, and run it against multiple parser specifications. It would be very irritating if the user had to work out what format the datetime string was in and then which method was most appropriate.</p>
<p>So, Builder lets you specify multiple specifications:</p>

<pre>    parse_datetime =&gt; [
        {
            params =&gt; [qw( year month day hour minute second )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day hour minute )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day hour )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)$/,
        },
    ],
</pre>
<p>It's an arrayref of specifications. A parser will be created that will try each of these specifications sequentially, in the order you specified.</p>
<p>There's a flaw with this though. In this example, we're building a parser for ICal datetimes. One can place a timezone id at the start of an ICal datetime. You might extract such an id with the following code:</p>

<pre>    if ( $date =~ s/^TZID=([^:]+):// ) {
        $time_zone = $1;
    }
    # Z at end means UTC
    elsif ( $date =~ s/Z$// ) {
        $time_zone = 'UTC';
    }
    else {
        $time_zone = 'floating';
    }
</pre>
<p>$date would end up without the id, and $time_zone would contain something appropriate to give to DateTime's <i>set_time_zone</i> method, or <i>time_zone</i> argument.</p>
<p>But how to get this scrap of code into your parser? You might be tempted to call the parser something else and build a small wrapper. There's no need though because an option is provided for preprocessing dates:</p>

<pre>    parse_datetime =&gt; [
        [ preprocess =&gt; \&amp;_parse_tz ],    # Only changed line!
        {
            params =&gt; [qw( year month day hour minute second )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day hour minute )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day hour )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)$/,
        },
        {
            params =&gt; [qw( year month day )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)$/,
        },
    ],
</pre>
<p>It will necessitate <i>_parse_tz</i> to be written, and that routine looks like this:</p>

<pre>    sub _parse_tz {
        my %args = @_;
        my ( $date, $p ) = @args{qw( input parsed )};
        if ( $date =~ s/^TZID=([^:]+):// ) {
            $p-&gt;{time_zone} = $1;
        }
        # Z at end means UTC
        elsif ( $date =~ s/Z$// ) {
            $p-&gt;{time_zone} = 'UTC';
        }
        else {
            $p-&gt;{time_zone} = 'floating';
        }
        return $date;
    }
</pre>
<p>On input it is given a hash containing two items: the input date and a hashref that will be used in the parsing. The return value from the routine is what the parser specifications will run against, and anything in the <i>parsed</i> hash ($p in the example) will be put in the call to &quot;DateTime-&gt;new(...)&quot;.</p>
<p>So, we now have a happily working ICal parser. It parses the assorted formats, and can also handle timezones. Is there anything else it needs to do? No. But we can make it work more efficiently.</p>
<p>At present, the specifications are tested sequentially. However, each one applies to strings of particular lengths. Thus we could be efficient and have the parser only test the given strings against a parser that handles that string length. Again, Builder makes it easy:</p>

<pre>    parse_datetime =&gt; [
        [ preprocess =&gt; \&amp;_parse_tz ],
        {
            length =&gt; 15,    # We handle strings of exactly 15 chars
            params =&gt; [qw( year month day hour minute second )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)$/,
        },
        {
            length =&gt; 13,                                # exactly 13 chars...
            params =&gt; [qw( year month day hour minute )],
            regex =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)$/,
        },
        {
            length =&gt; 11,                                    # 11..
            params =&gt; [qw( year month day hour )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)$/,
        },
        {
            length =&gt; 8,                                     # yes.
            params =&gt; [qw( year month day )],
            regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)$/,
        },
    ],
</pre>
<p>Now the created parser will create a parser that only runs specifications against appropriate strings.</p>
<p>So our complete code looks like:</p>

<pre>    package DateTime::Format::ICal;
    use strict;
    our $VERSION = '0.04';
    use DateTime::Format::Builder (
        parsers =&gt; {
            parse_datetime =&gt; [
                [ preprocess =&gt; \&amp;_parse_tz ],
                {
                    length =&gt; 15,
                    params =&gt; [qw( year month day hour minute second )],
                    regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)$/,
                },
                {
                    length =&gt; 13,
                    params =&gt; [qw( year month day hour minute )],
                    regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)$/,
                },
                {
                    length =&gt; 11,
                    params =&gt; [qw( year month day hour )],
                    regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)$/,
                },
                {
                    length =&gt; 8,
                    params =&gt; [qw( year month day )],
                    regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)$/,
                },
            ],
        },
    );
    sub _parse_tz {
        my %args = @_;
        my ( $date, $p ) = @args{qw( input parsed )};
        if ( $date =~ s/^TZID=([^:]+):// ) {
            $p-&gt;{time_zone} = $1;
        }
        # Z at end means UTC
        elsif ( $date =~ s/Z$// ) {
            $p-&gt;{time_zone} = 'UTC';
        }
        else {
            $p-&gt;{time_zone} = 'floating';
        }
        return $date;
    }
    1;
</pre>
<p>And that's an ICal parser. The actual DateTime::Format::ICal module also includes formatting methods and parsing for durations, but Builder doesn't support those yet. A drop in replacement (at the time of writing the replacement) can be found in the <i>examples</i> directory of the Builder distribution, along with similar variants of other common modules.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, DateTime::Format::Builder</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-Builder/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-Builder can be found at &lt;https://github.com/houseabsolute/DateTime-Format-Builder&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Iain Truskett &lt;spoon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
