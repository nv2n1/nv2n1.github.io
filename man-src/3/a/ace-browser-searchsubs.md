---
title: "Ace::Browser::SearchSubs(3)"
name: "ace-browser-searchsubs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-browser-searchsubs/"
description: "Ace::Browser::SearchSubs – Subroutines for AceBrowser search scripts"
---

<p>Ace::Browser::SearchSubs – Subroutines for AceBrowser search scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace;
  use Ace::Browser::AceSubs;
  use Ace::Browser::SearchSubs;
  use CGI qw(:standard);
  my $form = p(start_form,
               textfield(-name=&gt;'query'),
               end_form);
  AceSearchTable('Search for stuff',$form);
  ...
  my $query  = param('query');
  my $offset = AceSearchOffset;
  my ($objects,$count) = do_search($query,$offset);
  AceResultsTable($objects,$count,$offset,'Here are results');</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Browser::SearchSubs exports a set of constants and subroutines that are useful for creating AceBrowser search scripts.</p> <h3>CONSTANTS</h3>
<p>This package exports the following constants:</p>

<pre>  MAXOBJECTS     The maximum number of objects that can be displayed
                 per page.
  SEARCH_ICON    An icon to use for search links. This is deprecated.
                 Use Configuration-&gt;Search_icon instead.
</pre> <h3>FUNCTIONS</h3>
<p>These functions are exported:</p>
<dl> 
<dt>$offset = <b>AceSearchOffset()</b></dt> 
<dd>When the user is paging back and forth among a multi-page list of results, this function returns the index of the first item to display.</dd> 
<dt>AceSearchTable([{hash}],$title,@contents)</dt> 
<dd>Given a title and the HTML contents, this formats the search into a table and gives it the background and foreground colors used elsewhere for searches. The formatted search is then printed. <p>The HTML contents are usually a fill-out form. For convenience, you can provide the contents in multiple parts (lines or elements) and they will be concatenated together.</p> <p>If the first argument is a hashref, then its contents will be passed to <b>start_form()</b> to override the form arguments.</p> </dd> 
<dt>AceResultsTable($objects,$count,$offset,$title)</dt> 
<dd>This subroutine formats the results of a search into a pageable list and prints out the resulting HTML. The following arguments are required:  <pre> $objects   An array reference containing the objects to place in the
            table.
 $count     The total number of objects.
 $offset    The offset into the array, as returned by AceSearchOffset()
 $title     A title for the table.
    </pre> <p>The array reference should contain no more than MAXOBJECTS objects. The AceDB query should be arranged in such a way that this is the case. A typical idiom is the following:</p>  <pre>  my $offset = AceSearchOffset();
  my $query  = param('query');
  my $count;
  my @objs = $db-&gt;fetch(-query=&gt; $query,
                        -count  =&gt; MAXOBJECTS,
                        -offset =&gt; $offset,
                        -total =&gt; \$count
                       );
  AceResultsTable(\@objs,$count,$offset,'Here are the results');
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Object, Ace::Browser::SiteDefs, Ace::Browsr::AceSubs, the README.ACEBROWSER file.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
