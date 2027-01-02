---
title: "Wiki::Toolkit::Formatter::UseMod(3)"
name: "wiki-toolkit-formatter-usemod"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-formatter-usemod/"
description: "Wiki::Toolkit::Formatter::UseMod – UseModWiki-style formatting for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Formatter::UseMod – UseModWiki-style formatting for Wiki::Toolkit</p> <h2>DESCRIPTION</h2>
<p>A formatter backend for Wiki::Toolkit that supports UseMod-style formatting.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Formatter::UseMod;
  # Instantiate - see below for parameter details.
  my $formatter = Wiki::Toolkit::Formatter::UseMod-&gt;new( %config );
  # Format some text.
  my $cooked = $formatter-&gt;format($raw);
  # Find out which other nodes that text would link to.
  my @links_to = $formatter-&gt;find_internal_links($raw);</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $formatter = Wiki::Toolkit::Formatter::UseMod-&gt;new(
                 extended_links      =&gt; 0, # $FreeLinks
                 implicit_links      =&gt; 1, # $WikiLinks
                 force_ucfirst_nodes =&gt; 1, # $FreeUpper
                 use_headings        =&gt; 1, # $UseHeadings
                 allowed_tags        =&gt; [qw(b i)], # defaults to none
                 macros              =&gt; {},
                 pass_wiki_to_macros =&gt; 0,
                 node_prefix         =&gt; 'wiki.pl?',
                 node_suffix         =&gt; '',
                 edit_prefix         =&gt; 'wiki.pl?action=edit;id=',
                 edit_suffix         =&gt; '',
                 munge_urls          =&gt; 0,
                 external_link_class =&gt; 'external',
                 escape_url_commas   =&gt; 1,
  );
    </pre> <p>Parameters will default to the values shown above (apart from &quot;allowed_tags&quot;, which defaults to allowing no tags, and &quot;external_link_class&quot;, which defaults to false).</p> </dd>
</dl> <dl> 
<dt><b>Internal links</b></dt> 
<dd>&quot;node_prefix&quot;, &quot;node_suffix&quot;, &quot;edit_prefix&quot; and &quot;edit_suffix&quot; allow you to control the URLs generated for links to other wiki pages. So for example with the defaults given above, a link to the Home node will have the URL &quot;wiki.pl?Home&quot; and a link to the edit form for the Home node will have the URL &quot;wiki.pl?action=edit;id=Home&quot; <p>(Note that of course the URLs that you wish to have generated will depend on how your wiki application processes its CGI parameters - you can't just put random stuff in there and hope it works!)</p> <p>By default, any commas in these URLs will be escaped to %2C, in line with the default behaviour of URI::Escape. If you don't want this to happen, pass a false value to &quot;escape_url_commas&quot;.</p> </dd> 
<dt><b>Internal links - advanced options</b></dt> 
<dd>If you wish to have greater control over the links, you may use the &quot;munge_node_name&quot; parameter. The value of this should be a subroutine reference. This sub will be called on each internal link after all other formatting and munging <i>except</i> URL escaping has been applied. It will be passed the node name as its first parameter and should return a node name. Note that this will affect the URLs of internal links, but not the link text. <p>Example:</p>  <pre>  # The formatter munges links so node names are ucfirst.
  # Ensure 'state51' always appears in lower case in node names.
  munge_node_name =&gt; sub {
                         my $node_name = shift;
                         $node_name =~ s/State51/state51/g;
                         return $node_name;
                     }
    </pre> <p><b>Note:</b> This is <i>advanced</i> usage and you should only do it if you <i>really</i> know what you're doing. Consider in particular whether and how your munged nodes are going to be treated by &quot;retrieve_node&quot;.</p> </dd> 
<dt><b>External links</b></dt> 
<dd>By default, we emulate the UseModWiki behaviour of formatting external links with hardcoded square brackets around them. If you would instead prefer to control this with CSS, supply the &quot;external_link_class&quot; parameter to &quot;-&gt;new&quot; - the value of this parameter will be used as the class applied to the link (so it should be a valid CSS class name). Controlling the appearance with CSS is our recommended method, but the default is as described for reasons of backward compatibility.</dd> 
<dt><b>URL munging</b></dt> 
<dd>If you set &quot;munge_urls&quot; to true, then your URLs will be more user-friendly, for example  <pre>  http://example.com/wiki.cgi?Mailing_List_Managers
    </pre> <p>rather than</p>  <pre>  http://example.com/wiki.cgi?Mailing%20List%20Managers
    </pre> <p>The former behaviour is the actual UseMod behaviour, but requires a little fiddling about in your code (see &quot;node_name_to_node_param&quot;), so the default is to <b>not</b> munge URLs.</p> </dd> 
<dt><b>Macros</b></dt> 
<dd>Be aware that macros are processed <i>after</i> filtering out disallowed HTML tags and <i>before</i> transforming from wiki markup into HTML. They are also not called in any particular order. <p>The keys of macros should be either regexes or strings. The values can be strings, or, if the corresponding key is a regex, can be coderefs. The coderef will be called with the first nine substrings captured by the regex as arguments. I would like to call it with all captured substrings but apparently this is complicated.</p> <p>You may wish to have access to the overall wiki object in the subs defined in your macro. To do this:</p> </dd>
</dl> <ul> <li>Pass the wiki object to the &quot;-&gt;formatter&quot; call as described below.</li> <li>Pass a true value in the &quot;pass_wiki_to_macros&quot; parameter when calling &quot;-&gt;new&quot;.</li>
</ul> <p>If you do this, then <i>all</i> coderefs will be called with the wiki object as the first parameter, followed by the first nine captured substrings as described above. Note therefore that setting &quot;pass_wiki_to_macros&quot; may cause backwards compatibility issues.</p> <p>Macro examples:</p>

<pre>  # Simple example - substitute a little search box for '@SEARCHBOX'
  macros =&gt; {
      '@SEARCHBOX' =&gt;
                qq(&lt;form action=&quot;wiki.pl&quot; method=&quot;get&quot;&gt;
                   &lt;input type=&quot;hidden&quot; name=&quot;action&quot; value=&quot;search&quot;&gt;
                   &lt;input type=&quot;text&quot; size=&quot;20&quot; name=&quot;terms&quot;&gt;
                   &lt;input type=&quot;submit&quot;&gt;&lt;/form&gt;),
  }
  # More complex example - substitute a list of all nodes in a
  # category for '@INDEX_LINK [[Category Foo]]'
  pass_wiki_to_macros =&gt; 1,
  macros              =&gt; {
      qr/\@INDEX_LINK\s+\[\[Category\s+([^\]]+)]]/ =&gt;
          sub {
                my ($wiki, $category) = @_;
                my @nodes = $wiki-&gt;list_nodes_by_metadata(
                        metadata_type  =&gt; &quot;category&quot;,
                        metadata_value =&gt; $category,
                        ignore_case    =&gt; 1,
                );
                my $return = &quot;\n&quot;;
                foreach my $node ( @nodes ) {
                    $return .= &quot;* &quot;
                            . $wiki-&gt;formatter-&gt;format_link(
                                                       wiki =&gt; $wiki,
                                                       link =&gt; $node,
                                                           )
                            . &quot;\n&quot;;
                 }
                 return $return;
               },
  }
</pre> <dl> 
<dt><b>format</b></dt> 
<dd> <pre>  my $html = $formatter-&gt;format($submitted_content, $wiki);
    </pre> <p>Escapes any tags which weren't specified as allowed on creation, then interpolates any macros, then translates the raw Wiki language supplied into HTML.</p> <p>A Wiki::Toolkit object can be supplied as an optional second parameter. This object will be used to determine whether a linked-to node exists or not, and alter the presentation of the link accordingly. This is only really in here for use when this method is being called from within Wiki::Toolkit.</p> </dd> 
<dt><b>format_link</b></dt> 
<dd> <pre>  my $string = $formatter-&gt;format_link(
                                        link =&gt; &quot;Home Node&quot;,
                                        wiki =&gt; $wiki,
                                      );
    </pre> <p>An internal method exposed to make it easy to go from eg</p>  <pre>  * Foo
  * Bar
    </pre> <p>to</p>  <pre>  * &lt;a href=&quot;index.cgi?Foo&quot;&gt;Foo&lt;/a&gt;
  * &lt;a href=&quot;index.cgi?Bar&quot;&gt;Bar&lt;/a&gt;
    </pre> <p>See Macro Examples above for why you might find this useful.</p> <p>&quot;link&quot; should be something that would go inside your extended link delimiters. &quot;wiki&quot; is optional but should be a Wiki::Toolkit object. If you do supply &quot;wiki&quot; then the method will be able to check whether the node exists yet or not and so will call &quot;-&gt;make_edit_link&quot; instead of &quot;-&gt;make_internal_link&quot; where appropriate. If you don't supply &quot;wiki&quot; then &quot;-&gt;make_internal_link&quot; will be called always.</p> <p>This method used to be private so may do unexpected things if you use it in a way that I haven't tested yet.</p> </dd> 
<dt><b>find_internal_links</b></dt> 
<dd> <pre>  my @links_to = $formatter-&gt;find_internal_links( $content );
    </pre> <p>Returns a list of all nodes that the supplied content links to.</p> </dd> 
<dt><b>node_name_to_node_param</b></dt> 
<dd> <pre>  use URI::Escape;
  $param = $formatter-&gt;node_name_to_node_param( &quot;Recent Changes&quot; );
  my $url = &quot;wiki.pl?&quot; . uri_escape($param);
    </pre> <p>In usemod, the node name is encoded prior to being used as part of the URL. This method does this encoding (essentially, whitespace is munged into underscores). In addition, if &quot;force_ucfirst_nodes&quot; is in action then the node names will be forced ucfirst if they weren't already.</p> <p>Note that unless &quot;munge_urls&quot; was set to true when &quot;new&quot; was called, this method will do nothing.</p> </dd> 
<dt><b>node_param_to_node_name</b></dt> 
<dd> <pre>  my $node = $q-&gt;param('node') || &quot;&quot;;
  $node = $formatter-&gt;node_param_to_node_name( $node );
    </pre> <p>In usemod, the node name is encoded prior to being used as part of the URL, so we must decode it before we can get back the original node name.</p> <p>Note that unless &quot;munge_urls&quot; was set to true when &quot;new&quot; was called, this method will do nothing.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>The following methods can be overridden to provide custom behaviour.</p>
<dl> 
<dt><b>make_edit_link</b></dt> 
<dd> <pre>    my $link = $self-&gt;make_edit_link(
        title =&gt; &quot;Home Page&quot;,
        url   =&gt; &quot;http://example.com/?id=Home&quot;,
                                   );
    </pre> <p>This method will be passed a title and a url and should return an HTML snippet. For example, you can add a &quot;title&quot; attribute to the link like so:</p>  <pre>  sub make_edit_link {
      my ($self, %args) = @_;
      my $title = $args{title};
      my $url = $args{url};
      return qq|[$title]&lt;a href=&quot;$url&quot; title=&quot;create&quot;&gt;?&lt;/a&gt;|;
  }
    </pre> </dd> 
<dt><b>make_internal_link</b></dt> 
<dd> <pre>    my $link = $self-&gt;make_internal_link(
        title =&gt; &quot;Home Page&quot;,
        url   =&gt; &quot;http://example.com/?id=Home&quot;,
                                        );
    </pre> <p>This method will be passed a title and a url and should return an HTML snippet. For example, you can add a &quot;class&quot; attribute to the link like so:</p>  <pre>  sub make_internal_link {
      my ($self, %args) = @_;
      my $title = $args{title};
      my $url = $args{url};
      return qq|&lt;a href=&quot;$url&quot; class=&quot;internal&quot;&gt;$title&lt;/a&gt;|;
  }
    </pre> </dd> 
<dt><b>make_external_link</b></dt> 
<dd> <pre>    my $link = $self-&gt;make_external_link(
        title =&gt; &quot;London Perlmongers&quot;,
        url   =&gt; &quot;http://london.pm.org&quot;,
                                        );
    </pre> <p>This method will be passed a title and a url and should return an HTML snippet. For example, you can add a little icon after each external link like so:</p>  <pre>  sub make_external_link {
      my ($self, %args) = @_;
      my $title = $args{title};
      my $url = $args{url};
      return qq|&lt;a href=&quot;$url&quot;&gt;$title&lt;/a&gt; &lt;img src=&quot;external.gif&quot;&gt;|;
  }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li) and the Wiki::Toolkit team.</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2004 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2012 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>The OpenGuides London team (&lt;http://openguides.org/london/&gt;) sent some very helpful bug reports. A lot of the work of this module is done within chromatic's module, Text::WikiFormat.</p> <h2>CAVEATS</h2>
<p>This doesn't yet support all of UseMod's formatting features and options, by any means. This really truly <i>is</i> a 0.* release. Please send bug reports, omissions, patches, and stuff, to me at &quot;kake@earth.li&quot;.</p> <h2>NOTE ON USEMOD COMPATIBILITY</h2>
<p>UseModWiki &quot;encodes&quot; node names before making them part of a URL, so for example a node about Wombat Defenestration will have a URL like</p>

<pre>  http://example.com/wiki.cgi?Wombat_Defenestration
</pre>
<p>So if we want to emulate a UseModWiki exactly, we need to munge back and forth between node names as titles, and node names as CGI params.</p>

<pre>  my $formatter = Wiki::Toolkit::Formatter::UseMod-&gt;new( munge_urls =&gt; 1 );
  my $node_param = $q-&gt;param('id') || $q-&gt;param('keywords') || &quot;&quot;;
  my $node_name = $formatter-&gt;node_param_to_node_name( $node_param );
  use URI::Escape;
  my $url = &quot;http://example.com/wiki.cgi?&quot;
    . uri_escape(
       $formatter-&gt;node_name_to_node_param( &quot;Wombat Defenestration&quot; )
                 );
</pre> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>Text::WikiFormat</li> <li>UseModWiki (&lt;http://www.usemod.com/cgi-bin/wiki.pl&gt;)</li>
</ul>
