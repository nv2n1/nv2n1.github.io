---
title: "Data::Printer::Filter(3)"
name: "data-printer-filter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter/"
description: "Data::Printer::Filter – Create powerful stand-alone filters for Data::Printer"
---

<p>Data::Printer::Filter – Create powerful stand-alone filters for Data::Printer</p> <h2>SYNOPSIS</h2>
<p>Every time you say in your ".dataprinter" file:</p><pre><code>    filters = SomeFilter, OtherFilter</code></pre><p>Data::Printer will look for "Data::Printer::Filter::SomeFilter" and "Data::Printer::Filter::OtherFilter" on your @INC and load them. To load filters without a configuration file:</p><pre><code>    use DDP filters =&gt; ['SomeFilter', 'OtherFilter'];</code></pre><p>Creating your own filter module is super easy:</p><pre><code>    package Data::Printer::Filter::MyFilter;
    use Data::Printer::Filter;
    # this filter will run every time DDP runs into a string/number
    filter 'SCALAR' =&gt; sub {
        my ($scalar_ref, $ddp) = @_;
        if ($$scalar_ref =~ /password/) {
            return '*******';
        }
        return; # &lt;-- let other SCALAR filters have a go!
    };
    # you can also filter objects of any class!
    filter 'Some::Class' =&gt; sub {
        my ($object, $ddp) = @_;
        if (exists $object-&gt;{some_data}) {
            return $ddp-&gt;parse( $object-&gt;{some_data} );
        }
        else {
            return $object-&gt;some_method;
        }
    };</code></pre><p>Later, in your main code:</p><pre><code>    use DDP filters =&gt; ['MyFilter'];</code></pre><p>Or, in your ".dataprinter" file:</p><pre><code>    filters = MyFilter</code></pre><h2>DESCRIPTION</h2>
<p>Data::Printer lets you add custom filters to display data structures and objects as you see fit to better understand and inspect/debug its contents.</p>
<p>While you <i>can</i> put your filters inline in either your &quot;use&quot; statements or your inline calls to p(), like so:</p>

<pre>    use DDP filters =&gt; [{
        SCALAR =&gt; sub { 'OMG A SCALAR!!' }
    }];
    p @x, filters =&gt; [{ HASH =&gt; sub { die 'oh, noes! found a hash in my array' } }];
</pre>
<p>Most of the time you probably want to create full-featured filters as a standalone module, to use in many different environments and maybe even upload and share them on CPAN.</p>
<p>This is where &quot;Data::Printer::Filter&quot; comes in. Every time you &quot;use&quot; it in a package it will export the &quot;filter&quot; keyword which you can use to create your own filters.</p>
<p>Note: the loading <b>order of filters matter</b>. They will be called in order and the first one to return something for the data being analysed will be used.</p> <h2>HELPER FUNCTIONS</h2> <h3>filter TYPE, sub { ... };</h3>
<p>The &quot;filter&quot; function creates a new filter for <i>TYPE</i>, using the given subref. The subref receives two arguments: the item itself - be it an object or a reference to a standard Perl type - and the current Data::Printer::Object being used to parse the data.</p>
<p>Inside your filter you are expected to either return a string with whatever you want to display for that type/object, or an empty &quot;&quot;return;&quot;&quot; statement meaning <i>&quot;Nothing to do, my mistake, let other filters have a go&quot;</i> (which includes core filters from Data::Printer itself).</p>
<p>You may use the current Data::Printer::Object to issue formatting calls like:</p>
<ul> <li>&quot;$ddp-&gt;indent&quot; - adds to the current indentation level.</li> <li>&quot;$ddp-&gt;outdent&quot; - subtracts from the current indentation level.</li> <li>&quot;$ddp-&gt;newline&quot; - returns a string containing a lineabreak and the proper number of spaces for the right indentation. It also accounts for the &quot;multiline&quot; option so you don't have to worry about it.</li> <li>&quot;$ddp-&gt;maybe_colorize( $string, 'label', 'default_color' )&quot; - returns the given string either unmodified (if the output is not colored) or with the color set for <i>'label'</i> (e.g. &quot;class&quot;, &quot;array&quot;, &quot;brackets&quot;). You are encouraged to provide your own custom colors by labelling them &quot;filter_*&quot;, which is guaranteed to never collide with a core color label.</li> <li>&quot;$ddp-&gt;extra_config&quot; - all options set by the user either in calls to DDP or in the &quot;.dataprinter&quot; file that are not used by Data::Printer itself will be put here. You are encouraged to provide your own customization options by labelling them &quot;filter_*&quot;, which is guaranteed to never collide with a local setting.</li> <li>&quot;$ddp-&gt;parse( $data )&quot; - parses and returns the string output of the given data structure.</li>
</ul> <h2>COMPLETE ANNOTATED EXAMPLE</h2>
<p>As an example, let's create a custom filter for arrays using all the options above:</p>

<pre>    filter ARRAY =&gt; sub {
        my ($array_ref, $ddp) = @_;
        my $output;
        if ($ddp-&gt;extra_config-&gt;{filter_array}{header}) {
            $output = $ddp-&gt;maybe_colorize(
                'got this array:',
                'filter_array_header',
                '#cc7fa2'
            );
        }
        $ddp-&gt;indent;
        foreach my $element (@$ref) {
            $output .= $ddp-&gt;newline . $ddp-&gt;parse($element);
        }
        $ddp-&gt;outdent;
        return $output;
    };
</pre>
<p>Then whenever you pass an array to Data::Printer, it will call this code. First it checks if the user has our made up custom option <i>'filter_array.header'</i>. It can be set either with:</p>

<pre>    use DDP filter_array =&gt; { header =&gt; 1 };
</pre>
<p>Or on &quot;.dataprinter&quot; as:</p>

<pre>    filter_array.header = 1
</pre>
<p>If it is set, we'll start the output string with <i>&quot;got this array&quot;</i>, colored in whatever color was set by the user under the &quot;filter_array_header&quot; color tag - and defaulting to '#cc7fa2' in this case.</p>
<p>Then it updates the indentation, so any call to &quot;$ddp-&gt;newline&quot; will add an extra level of indentation to our output.</p>
<p>After that we walk through the array using &quot;foreach&quot; and append each element to our output string as <i>newline + content</i>, where the content is whatever string was returned from &quot;$ddp-&gt;parse&quot;. Note that, if the element or any of its subelements is an array, our filter will be called again, this time for the new content.</p>
<p>Check Data::Printer::Object for extra documentation on the methods used above and many others!</p> <h2>DECORATING EXISTING FILTERS</h2>
<p>It may be the case where you want to call this filter and manipulate the result. To do so, make sure you make a named subroutine for your filters instead of using an anonymous one. For instance, all of Data::Printer's filters for core types have a 'parse' public function you can use:</p>

<pre>    my $str = Data::Printer::Filter::HASH::parse($ref, $ddp);
</pre> <h2>AVAILABLE FILTERS</h2>
<p>Data::Printer comes with filters for all Perl data types and several filters for popular Perl modules available on CPAN. Take a look at the Data::Printer::Filter namespace &lt;https://metacpan.org/search?q=Data%3A%3APrinter%3A%3AFilter&gt; for a complete list!</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
