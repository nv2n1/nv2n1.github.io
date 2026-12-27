---
title: "Test2::Manual::Tooling::Formatter(3)"
name: "test2-manual-tooling-formatter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-formatter/"
description: "Test2::Manual::Tooling::Formatter – How to write a custom formatter, in our case a JSONL formatter."
---

<p>Test2::Manual::Tooling::Formatter – How to write a custom formatter, in our case a JSONL formatter.</p> <h2>DESCRIPTION</h2>
<p>This tutorial explains a minimal formatter that outputs each event as a json string on its own line. A true formatter will probably be significantly more complicated, but this will give you the basics needed to get started.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Formatter::MyFormatter;
    use strict;
    use warnings;
    use JSON::MaybeXS qw/encode_json/;
    use base qw/Test2::Formatter/;
    sub new { bless {}, shift }
    sub encoding {};
    sub write {
        my ($self, $e, $num, $f) = @_;
        $f ||= $e-&gt;facet_data;
        print encode_json($f), &quot;\n&quot;;
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>use base qw/Test2::Formatter/;</dt> 
<dd>All formatters should inherit from Test2::Formatter.</dd> 
<dt>sub new { bless {}, shift }</dt> 
<dd>Formatters need to be instantiable objects, this is a minimal new() method.</dd> 
<dt>sub encoding {};</dt> 
<dd>For this example we leave this sub empty. In general you should implement this sub to make sure you honor situations where the encoding is set. Test2::V0 itself will try to set the encoding to UTF8.</dd> 
<dt>sub write { ... }</dt> 
<dd>The write() method is the most important, each event is sent here.</dd> 
<dt>my ($self, $e, $num, $f) = @_;</dt> 
<dd>The write() method receives 3 or 4 arguments, the fourth is optional.</dd>
</dl> <dl> 
<dt>$self</dt> 
<dd>The formatter itself.</dd> 
<dt>$e</dt> 
<dd>The event being written</dd> 
<dt>$num</dt> 
<dd>The most recent assertion number. If the event being processed is an assertion then this will have been bumped by 1 since the last call to write. For non assertions this number is set to the most recent assertion.</dd> 
<dt>$f</dt> 
<dd>This MAY be a hashref containing all the facet data from the event. More often then not this will be undefined. This is only set if the facet data was needed by the hub, and it usually is not.</dd>
</dl> 
<dl> 
<dt>$f ||= $e-&gt;facet_data;</dt> 
<dd>We want to dump the event facet data. This will set $f to the facet data unless we already have the facet data.</dd> 
<dt>print encode_json($f), &quot;\n&quot;;</dt> 
<dd>This line prints the JSON encoded facet data, and a newline.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
