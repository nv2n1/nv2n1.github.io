---
title: "Badger::Duration(3)"
name: "badger-duration"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-duration/"
description: "Badger::Duration – simple class for representing durations"
---

<p>Badger::Duration – simple class for representing durations</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Duration 'Duration';
    my $d = Duration('7 days 4 hours 20 minutes');
    print "$d is ", $d-&gt;seconds, " seconds\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module for parsing durations.</p>
<p>It is ideally suited for things like the calculation of expiry times (e.g. for cookies, items in a cache, etc) allowing them to be specified in human-friendly format, e.g. &quot;4 minutes 20 seconds&quot; (or various alternatives).</p> <h2>EXPORTABLE SUBROUTINES</h2> <h3>DURATION</h3>
<p>This is a shortcut alias to &quot;Badger::Duration&quot;.</p>

<pre>    use Badger::Duration 'DURATION';
    
    my $duration = DURATION-&gt;new(
        hours   =&gt; 4,
        minutes =&gt; 20,
    );              # same as Badger::Duration-&gt;new(...);
</pre> <h3><b>Duration()</b></h3>
<p>This subroutine returns the name of the &quot;Badger::Duration&quot; class when called without arguments. Thus it can be used as an alias for &quot;Badger::Duration&quot; as per DURATION.</p>

<pre>    use Badger::Duration 'Duration';
    
    my $duration = Duration-&gt;new(...);  # same as Badger::Duration-&gt;new(...);
</pre>
<p>When called with arguments, it creates a new &quot;Badger::Duration&quot; object.</p>

<pre>    my $duration = Duration(...);       # same as Badger::Duration-&gt;new(...);
</pre> <h2>METHODS</h2>
<p>The following methods are defined in addition to those inherited from the Badger::Comparable and Badger::Base base classes.</p> <h3><b>new()</b></h3>
<p>Constructor method to create a new &quot;Badger::Duration&quot; object. The duration can be specified as a single &quot;duration&quot; parameter.</p>

<pre>    my $d = Badger::Duration-&gt;new(
        duration =&gt; '4 minutes 20 seconds'
    );
</pre>
<p>The duration string can contain any number of &quot;&lt;number&gt; &lt;duration&gt;&quot; sequences separate by whitespace, commas or the word &quot;and&quot;. The following are all valid:</p>

<pre>    4 minutes 20 seconds
    4 minutes,20 seconds
    4 minutes, 20 seconds
    4 minutes and 20 seconds
</pre>
<p>The canonical names for durations are: &quot;year&quot;, &quot;month&quot;, &quot;day&quot;, &quot;hour&quot;, &quot;minute&quot; and &quot;second&quot;. The following aliases may be used:</p>
<dl> 
<dt>second</dt> 
<dd> <pre>    s sec secs seconds
    </pre> </dd> 
<dt>minute</dt> 
<dd> <pre>    m min mins minutes
    </pre> </dd> 
<dt>hour</dt> 
<dd> <pre>    h hr hrs hours
    </pre> </dd> 
<dt>day</dt> 
<dd> <pre>    d days
    </pre> </dd> 
<dt>week</dt> 
<dd> <pre>    w wk weeks
    </pre> </dd> 
<dt>month</dt> 
<dd> <pre>    M mon mons months
    </pre> </dd> 
<dt>year</dt> 
<dd> <pre>    y yr yrs years
    </pre> </dd>
</dl>
<p>A duration can also be specified using named parameters:</p>

<pre>    my $d = Badger::Duration-&gt;new(
        minutes =&gt; 4,
        seconds =&gt; 20,
    );
</pre>
<p>Or by reference to a hash array:</p>

<pre>    my $d = Badger::Duration-&gt;new({
        minutes =&gt; 4,
        seconds =&gt; 20,
    });
</pre>
<p>This can also be specified as an explicit &quot;duration&quot; option if you prefer:</p>

<pre>    my $d = Badger::Duration-&gt;new(
        duration =&gt; {
            minutes =&gt; 4,
            seconds =&gt; 20,
        }
    );
</pre>
<p>In all cases, any of the valid aliases for durations may be used, e.g.</p>

<pre>    my $d = Badger::Duration-&gt;new(
        h =&gt; 1,
        m =&gt; 4,
        s =&gt; 20,
    );
</pre> <h3><b>duration()</b></h3>
<p>Returns a reference to a hash array containing the canonical values of the duration.</p>

<pre>    my $d = Badger::Duration-&gt;new(
        duration =&gt; '4 hours 20 minutes'
    );
    my $h = $d-&gt;duration;
    print $h-&gt;{ hour   };     # 4
    print $h-&gt;{ minute };     # 20
</pre> <h3><b>seconds()</b></h3>
<p>Returns the total number of seconds for the duration.</p>

<pre>    my $d = Badger::Duration-&gt;new(
        duration =&gt; '4 hours 20 minutes'
    );
    print $d-&gt;seconds;      # 15600
</pre> <h3>compare($that)</h3>
<p>This method is defined to enable the functionality provided by the Badger::Comparable base class.</p>

<pre>    use Badger::Duration 'Duration';
    my $d1 = Duration('4 hours 20 minutes');
    my $d2 = Duration('270 minutes');
    if ($d1 &lt; $d2) {
        # ...do something...
    }
</pre> <h3><b>text()</b></h3>
<p>Returns a canonical text representation of the duration.</p>

<pre>    use Badger::Duration 'Duration';
    my $d1 = Duration('4 hrs 20 mins');
    print $d1-&gt;text;            # 4 hours 20 minutes
</pre>
<p>Note that the units will be pluralised appropriately. e.g.</p>

<pre>    1 hour 1 minute 1 second
    2 hours 2 minutes 2 seconds
</pre>
<p>This method is bound to the auto-stringification operation which is a fancy way of saying it gets called automatically when you simply print a &quot;Badger::Duration&quot; object.</p>

<pre>    print $d1;                  # 4 hours 20 minutes
</pre> <h2>INTERNAL METHODS</h2> <h3>init($config)</h3>
<p>Object initialisation method called automatically by the <b>new()</b> constructor method inherited from the Badger::Base base class.</p> <h3>parse_text($text)</h3>
<p>Internal method to parse a text string and return a hash reference of canonical values.</p> <h3>parse_hash($hash)</h3>
<p>Internal method to parse a hash reference and return another hash reference of canonical values (e.g. after mapping aliases to canonical names).</p> <h3>count_seconds($hash)</h3>
<p>Counts the total number of seconds in a duration passed by reference to a hash array.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
