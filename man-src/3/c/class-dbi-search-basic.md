---
title: "Class::DBI::Search::Basic(3)"
name: "class-dbi-search-basic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-search-basic/"
description: "Class::DBI::Search::Basic – Simple Class::DBI search"
---

<p>Class::DBI::Search::Basic – Simple Class::DBI search</p> <h2>SYNOPSIS</h2>
<pre><code>        my $searcher = Class::DBI::Search::Basic-&gt;new(
                $cdbi_class, @search_args
        );
        my @results = $searcher-&gt;run_search;
        # Over in your Class::DBI subclass:
        
        __PACKAGE__-&gt;add_searcher(
                search  =&gt; "Class::DBI::Search::Basic",
          isearch =&gt; "Class::DBI::Search::Plugin::CaseInsensitive",
        );</code></pre><h2>DESCRIPTION</h2>
<p>This is the start of a pluggable Search infrastructure for Class::DBI.</p>
<p>At the minute Class::DBI::Search::Basic doubles up as both the default search within Class::DBI as well as the search base class. We will probably need to tease this apart more later and create an abstract base class for search plugins.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $searcher = Class::DBI::Search::Basic-&gt;new(
                $cdbi_class, @search_args
        );
</pre>
<p>A Searcher is created with the class to which the results will belong, and the arguments passed to the search call by the user.</p> <h3>opt</h3>
<pre>        if (my $order = $self-&gt;opt('order_by')) { ... }
</pre>
<p>The arguments passed to search may contain an options hash. This will return the value of a given option.</p> <h3>run_search</h3>
<pre>        my @results = $searcher-&gt;run_search;
        my $iterator = $searcher-&gt;run_search;
</pre>
<p>Actually run the search.</p> <h2>SUBCLASSING</h2> <h3>sql / bind / fragment</h3>
<p>The actual mechanics of generating the SQL and executing it split up into a variety of methods for you to override.</p>
<p><b>run_search()</b> is implemented as:</p>

<pre>  return $cdbi-&gt;sth_to_objects($self-&gt;sql, $self-&gt;bind);
</pre>
<p>Where <b>sql()</b> is</p>

<pre>  $cdbi-&gt;sql_Retrieve($self-&gt;fragment);
</pre>
<p>There are also a variety of private methods underneath this that could be overridden in a pinch, but if you need to do this I'd rather you let me know so that I can make them public, or at least so that I don't remove them from under your feet.</p>
