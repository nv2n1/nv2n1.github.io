---
title: "SQL::Translator::Filter::Names(3)"
name: "sql-translator-filter-names"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-filter-names/"
description: "SQL::Translator::Filter::Names – Tweak the names of schema objects."
---

<p>SQL::Translator::Filter::Names – Tweak the names of schema objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  #! /usr/bin/perl -w
  use SQL::Translator;
  # Lowercase all table names and upper case the first letter of all field
  # names. (MySql style!)
  #
  my $sqlt = SQL::Translator-&gt;new(
      filename =&gt; \@ARGV,
      from     =&gt; 'MySQL',
      to       =&gt; 'MySQL',
      filters =&gt; [
        Names =&gt; {
            'tables' =&gt; 'lc',
            'fields' =&gt; 'ucfirst',
        },
      ],
  ) || die "SQLFairy error : ".SQL::Translator-&gt;error;
  print($sqlt-&gt;translate) || die "SQLFairy error : ".$sqlt-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Tweak the names of schema objects by providing functions to filter the names from the given into the desired forms.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), SQL::Translator</p>
<dl> 
<dt>Name Groups</dt> 
<dd>Define a bunch of useful groups to run the name filters over. e.g. all, fkeys, pkeys etc.</dd> 
<dt>More Functions</dt> 
<dd>e.g. camelcase, titlecase, single word etc. Also a way to pass in a regexp. <p>May also want a way to pass in arguments for the func e.g. prefix.</p> </dd> 
<dt>Multiple Filters on the same name (filter order)?</dt> 
<dd>Do we actually need this, you could just run lots of filters. Would make adding func args to the interface easier.  <pre>    filters =&gt; [
        [ 'Names', { all =&gt; 'lc' } ],
        [ 'Names', {
            tables =&gt; 'lc',
            fields =&gt; 'ucfirst',
        } ],
    ],
    </pre> <p>Mind you if you could give the filter a list this wouldn't be a problem!</p>  <pre>    filters =&gt; [
        [ 'Names',
            all    =&gt; 'lc'
            fields =&gt; 'ucfirst',
        ],
    ],
    </pre> <p>Which is nice. Might have to change the calling conventions for filters. Would also provide an order to run the filters in rather than having to hard code it into the filter it's self.</p> </dd>
</dl>
