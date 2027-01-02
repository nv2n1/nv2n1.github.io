---
title: "OpenGuides::CGI(3)"
name: "openguides-cgi"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-cgi/"
description: "OpenGuides::CGI – An OpenGuides helper for CGI-related things."
---

<p>OpenGuides::CGI – An OpenGuides helper for CGI-related things.</p> <h2>DESCRIPTION</h2>
<p>Does CGI stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<p>Saving preferences in a cookie:</p><pre><code>  use OpenGuides::CGI;
  use OpenGuides::Config;
  use OpenGuides::Template;
  use OpenGuides::Utils;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $cookie = OpenGuides::CGI-&gt;make_prefs_cookie(
      config                     =&gt; $config,
      username                   =&gt; "Kake",
      include_geocache_link      =&gt; 1,
      preview_above_edit_box     =&gt; 1,
      latlong_traditional        =&gt; 1,
      omit_help_links            =&gt; 1,
      show_minor_edits_in_rc     =&gt; 1,
      default_edit_type          =&gt; "tidying",
      cookie_expires             =&gt; "never",
      track_recent_changes_views =&gt; 1,
      display_google_maps        =&gt; 1,
      is_admin                   =&gt; 1
  );
  my $wiki = OpenGuides::Utils-&gt;make_wiki_object( config =&gt; $config );
  print OpenGuides::Template-&gt;output( wiki     =&gt; $wiki,
                                      config   =&gt; $config,
                                      template =&gt; "preferences.tt",
                                      cookies  =&gt; $cookie
  );
  # and to retrive prefs later:
  my %prefs = OpenGuides::CGI-&gt;get_prefs_from_cookie(
      config =&gt; $config
  );</code></pre><p>Tracking visits to Recent Changes:</p><pre><code>  use OpenGuides::CGI;
  use OpenGuides::Config;
  use OpenGuides::Template;
  use OpenGuides::Utils;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $cookie = OpenGuides::CGI-&gt;make_recent_changes_cookie(
      config =&gt; $config,
  );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>extract_node_param</b></dt> 
<dd> <pre>    my $config_file = $ENV{OPENGUIDES_CONFIG_FILE} || &quot;wiki.conf&quot;;
    my $config = OpenGuides::Config-&gt;new( file =&gt; $config_file );
    my $guide = OpenGuides-&gt;new( config =&gt; $config );
    my $wiki = $guide-&gt;wiki;
    my $q = CGI-&gt;new;
    my $node_param = OpenGuides::CGI-&gt;extract_node_param(
                        wiki =&gt; $wiki, cgi_obj =&gt; $q );
    </pre> <p>Returns the title, id, or keywords parameter from the URL. Normally this will be something like &quot;British_Museum&quot;, i.e. with underscores instead of spaces. However if the URL does contain spaces (encoded as %20 or +), the return value will be e.g. &quot;British Museum&quot; instead.</p> <p>Croaks unless a Wiki::Toolkit object is supplied as &quot;wiki&quot; and a CGI object is supplied as &quot;cgi_obj&quot;.</p> </dd> 
<dt><b>extract_node_name</b></dt> 
<dd> <pre>    my $config_file = $ENV{OPENGUIDES_CONFIG_FILE} || &quot;wiki.conf&quot;;
    my $config = OpenGuides::Config-&gt;new( file =&gt; $config_file );
    my $guide = OpenGuides-&gt;new( config =&gt; $config );
    my $wiki = $guide-&gt;wiki;
    my $q = CGI-&gt;new;
    my $node_name = OpenGuides::CGI-&gt;extract_node_name(
                        wiki =&gt; $wiki, cgi_obj =&gt; $q );
    </pre> <p>Returns the name of the node the user wishes to display/manipulate, as we expect it to be stored in the database. Normally this will be something like &quot;British Museum&quot;, i.e. with spaces in. Croaks unless a Wiki::Toolkit object is supplied as &quot;wiki&quot; and a CGI object is supplied as &quot;cgi_obj&quot;.</p> </dd> 
<dt><b>escape</b></dt> 
<dd> <pre>    my $param = OpenGuides::CGI-&gt;escape( &quot;foo?!!??!?!&quot; );
    </pre> <p>Does exactly the same as CGI-&gt;escape (that is, encodes a string so it can safely be included in a URL), but doesn't escape commas (because it's not necessary, and looks ugly).</p> </dd> 
<dt><b>check_spaces_redirect</b></dt> 
<dd> <pre>    my $config_file = $ENV{OPENGUIDES_CONFIG_FILE} || &quot;wiki.conf&quot;;
    my $config = OpenGuides::Config-&gt;new( file =&gt; $config_file );
    my $guide = OpenGuides-&gt;new( config =&gt; $config );
    my $q = CGI-&gt;new;
    my $url = OpenGuides::CGI-&gt;check_spaces_redirect(
                                 wiki =&gt; $wiki, cgi_obj =&gt; $q );
    </pre> <p>If the user seems to have typed a URL with spaces in the node param instead of underscores, this method will return the URL with the underscores put in. Otherwise, it returns false.</p> </dd> 
<dt><b>make_prefs_cookie</b></dt> 
<dd> <pre>  my $cookie = OpenGuides::CGI-&gt;make_prefs_cookie(
      config                     =&gt; $config,
      username                   =&gt; &quot;Kake&quot;,
      include_geocache_link      =&gt; 1,
      preview_above_edit_box     =&gt; 1,
      latlong_traditional        =&gt; 1,
      omit_help_links            =&gt; 1,
      show_minor_edits_in_rc     =&gt; 1,
      default_edit_type          =&gt; &quot;tidying&quot;,
      cookie_expires             =&gt; &quot;never&quot;,
      track_recent_changes_views =&gt; 1,
      display_google_maps        =&gt; 1,
      is_admin                   =&gt; 1
  );
    </pre> <p>Croaks unless an OpenGuides::Config object is supplied as &quot;config&quot;. Acceptable values for &quot;cookie_expires&quot; are &quot;never&quot;, &quot;month&quot;, &quot;year&quot;; anything else will default to &quot;month&quot;.</p> </dd> 
<dt><b>get_prefs_from_cookie</b></dt> 
<dd> <pre>  my %prefs = OpenGuides::CGI-&gt;get_prefs_from_cookie(
      config =&gt; $config,
      cookies =&gt; \@cookies
  );
    </pre> <p>Croaks unless an OpenGuides::Config object is supplied as &quot;config&quot;. Returns default values for any parameter not specified in cookie.</p> <p>If &quot;cookies&quot; is provided, and includes a preferences cookie, this overrides any preferences cookie submitted by the browser.</p> </dd> 
<dt><b>make_recent_changes_cookie</b></dt> 
<dd> <pre>  my $cookie = OpenGuides::CGI-&gt;make_recent_changes_cookie(
      config =&gt; $config,
  );
    </pre> <p>Makes a cookie that stores the time now as the time of the latest visit to Recent Changes. Or, if &quot;clear_cookie&quot; is specified and true, makes a cookie with an expiration date in the past:</p>  <pre>  my $cookie = OpenGuides::CGI-&gt;make_recent_changes_cookie(
      config       =&gt; $config,
      clear_cookie =&gt; 1,
  );
    </pre> </dd> 
<dt><b>get_last_recent_changes_visit_from_cookie</b></dt> 
<dd> <pre>  my %prefs = OpenGuides::CGI-&gt;get_last_recent_changes_visit_from_cookie(
      config =&gt; $config
  );
    </pre> <p>Croaks unless an OpenGuides::Config object is supplied as &quot;config&quot;. Returns the time (as seconds since epoch) of the user's last visit to Recent Changes.</p> </dd> 
<dt><b>make_index_form_dropdowns</b></dt> 
<dd> <pre>    my @dropdowns = OpenGuides::CGI-&gt;make_index_form_dropdowns (
        guide    =&gt; $guide,
        selected =&gt; [
                      { type =&gt; &quot;category&quot;, value =&gt; &quot;pubs&quot; },
                      { type =&gt; &quot;locale&quot;, value =&gt; &quot;holborn&quot; },
                    ],
    );
    %tt_vars = ( %tt_vars, dropdowns =&gt; \@dropdowns );
    # In the template
    [% FOREACH dropdown = dropdowns %]
      [% dropdown.type.ucfirst | html %]:
      [% dropdown.html %]
      &lt;br /&gt;
    [% END %]
    </pre> <p>Makes HTML dropdown selects suitable for passing to an indexing template.</p> <p>The &quot;selected&quot; argument is optional; if supplied, it gives default values for the dropdowns. At least one category and one locale dropdown will be returned; if no defaults are given for either then they'll default to everything/everywhere.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
