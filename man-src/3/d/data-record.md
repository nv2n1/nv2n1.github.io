---
title: "Data::Record(3)"
name: "data-record"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-record/"
description: "Data::Record – \"split\" on steroids"
---

<p>Data::Record – &quot;split&quot; on steroids</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  use Regexp::Common;
  use Data::Record;
  my $record = Data::Record-&gt;new({
    split  =&gt; "\n",
    unless =&gt; $RE{quoted},
  });
  my @data = $record-&gt;records($data);</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes we need data split into records and a simple split on the input record separator ($/) or some other value fails because the values we're splitting on may allowed in other parts of the data. Perhaps they're quoted. Perhaps they're embedded in other data which should not be split up.</p>
<p>This module allows you to specify what you wish to split the data on, but also speficy an &quot;unless&quot; regular expression. If the text in question matches the &quot;unless&quot; regex, it will not be split there. This allows us to do things like split on newlines unless newlines are embedded in quotes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Common usage:</p>

<pre> my $record = Data::Record-&gt;new({
    split  =&gt; qr/$split/,
    unless =&gt; qr/$unless/,
 });
</pre>
<p>Advanced usage:</p>

<pre> my $record = Data::Record-&gt;new({
    split  =&gt; qr/$split/,
    unless =&gt; qr/$unless/,  # optional
    token  =&gt; $token,       # optional
    chomp  =&gt; 0,            # optional
    limit  =&gt; $limit,       # optional (do not use with trim)
    trim   =&gt; 1,            # optional (do not use with limit)
    fields =&gt; {
        split  =&gt; ',',
        unless =&gt; $RE{quoted}, # from Regexp::Common
    }
 });
</pre>
<p>The constructor takes a hashref of key/value pairs to set the behavior of data records to be created.</p>
<ul> <li>split <p>This is the value to split the data on. It may be either a regular expression or a string.</p> <p>Defaults to the current input record separator ($/).</p> </li> <li>unless <p>Data will be split into records matching the split value <i>unless</i> they also match this value. No default.</p> <p>If you do not have an &quot;unless&quot; value, use of this module is overkill.</p> </li> <li>token <p>You will probably never need to set this value.</p> <p>Internally, this module attempts to find a token which does not match any text found in the data to be split and also does not match the split value. This is necessary because we mask the data we don't want to split using this token. This allows us to split the resulting text.</p> <p>In the unlikely event that the module cannot find a token which is not in the text, you may set the token value yourself to some string value. Do not set it to a regular expression.</p> </li> <li>chomp <p>By default, the split value is discarded (chomped) from each record. Set this to a true value to keep the split value on each record. This differs slightly from how it's done with split and capturing parentheses:</p>  <pre>  split /(\,)/, '3,4,5';
    </pre> <p>Ordinarily, this results in the following list:</p>  <pre> ( 3, ',', 4, ',', 5 )
    </pre> <p>This module assumes you want those values <i>with</i> the preceding record. By setting chomp to false, you get the following list:</p>  <pre> ( '3,', '4,' 5 )
    </pre> </li> <li>limit <p>The default split behavior is similar to this:</p>  <pre> split $split_regex, $data;
    </pre> <p>Setting &quot;limit&quot; will cause the behavior to act like this:</p>  <pre> split $split_regex, $data, $limit
    </pre> <p>See &quot;perldoc -f split&quot; for more information about the behavior of &quot;limit&quot;.</p> <p>You may not set both &quot;limit&quot; and &quot;trim&quot; in the constructor.</p> </li> <li>trim <p>By default, we return all records. This means that due to the nature of split and how we're doing things, we sometimes get a trailing null record. However, setting this value causes the module to behave as if we had done this:</p>  <pre> split $split_regex, $data, 0;
    </pre> <p>When &quot;split&quot; is called with a zero as the third argument, trailing null values are discarded. See &quot;perldoc -f split&quot; for more information.</p> <p>You may not set both &quot;limit&quot; and &quot;trim&quot; in the constructor.</p> <p><b>Note</b>: This does <i>not</i> trim white space around returned records.</p> </li> <li>fields <p>By default, individual records are returned as strings. If you set &quot;fields&quot;, you pass in a hashref of arguments that are identical to what &quot;new&quot; would take and resulting records are returned as array references processed by a new &quot;Data::Record&quot; instance.</p> <p>Example: a quick CSV parser which assumes that commas and newlines may both be in quotes:</p>  <pre> # four lines, but there are only three records! (newline in quotes)
 $data = &lt;&lt;'END_DATA';
 1,2,&quot;programmer, perl&quot;,4,5
 1,2,&quot;programmer,
 perl&quot;,4,5
 1,2,3,4,5
 END_DATA
  
 $record = $RECORD-&gt;new({
     split  =&gt; &quot;\n&quot;,
     unless =&gt; $quoted,
     trim   =&gt; 1,
     fields =&gt; {
         split  =&gt; &quot;,&quot;,
         unless =&gt; $quoted,
     }
 });
 my @records = $record-&gt;records($data);
 foreach my $fields (@records) {
   foreach my $field = (@$fields);
     # do something
   }
 }
    </pre> <p>Note that above example will not remove the quotes from individual fields.</p> </li>
</ul> <h3>split</h3>
<pre>  my $split = $record-&gt;split;
  $record-&gt;split($on_value);
</pre>
<p>Getter/setter for split value. May be a regular expression or a scalar value.</p> <h3>unless</h3>
<pre> my $unless = $self-&gt;unless;
 $self-&gt;unless($is_value);
</pre>
<p>Getter/setter for unless value. May be a regular expression or a scalar value.</p> <h3>chomp</h3>
<pre>  my $chomp = $record-&gt;chomp;
  $record-&gt;chomp(0);
</pre>
<p>Getter/setter for boolean chomp value.</p> <h3>limit</h3>
<pre>  my $limit = $record-&gt;limit;
  $record-&gt;limit(3);
</pre>
<p>Getter/setter for integer limit value.</p> <h3>trim</h3>
<pre>  my $trim = $record-&gt;trim;
  $record-&gt;trim(1);
</pre>
<p>Getter/setter for boolean limit value. Setting this value will cause any previous &quot;limit&quot; value to be overwritten.</p> <h3>token</h3>
<pre>  my $token = $record-&gt;token;
  $record-&gt;token($string_not_found_in_text);
</pre>
<p>Getter/setter for token value. Token must be a string that does not match the split value and is not found in the text.</p>
<p>You can return the current token value if you have set it in your code. If you rely on this module to create a token (this is the normal behavior), it is not available via this method until &quot;records&quot; is called.</p>
<p>Setting the token to an undefined value causes Data::Record to try and find a token itself.</p>
<p>If the token matches the split value, this method will croak when you attempt to set the token.</p>
<p>If the token is found in the data, the &quot;records&quot; method will croak when it is called.</p> <h3>records</h3>
<pre>  my @records = $record-&gt;records($data);
</pre>
<p>Returns @records for $data based upon current split criteria.</p> <h2>BUGS</h2>
<p>It's possible to get erroneous results if the split value is &quot;/\d+/&quot;. I've tried to work around this. Please let me know if there is a problem.</p> <h2>CAVEATS</h2>
<p>This module must read <i>all</i> of the data at once. This can make it slow for larger data sets.</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid [at] cpan [dot] org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-data-record@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Data-Record&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the Monks for inspiration from &lt;http://perlmonks.org/index.pl?node_id=492002&gt;.</p>
<p>0.02 Thanks to Smylers and Stefano Rodighiero for catching POD errors.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
