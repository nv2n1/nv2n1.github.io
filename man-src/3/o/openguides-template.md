---
title: "OpenGuides::Template(3)"
name: "openguides-template"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-template/"
description: "OpenGuides::Template – Do Template Toolkit related stuff for OpenGuides applications."
---

<p>OpenGuides::Template – Do Template Toolkit related stuff for OpenGuides applications.</p> <h2>DESCRIPTION</h2>
<p>Does all the Template Toolkit stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpenGuides::Config;
  use OpenGuides::Utils;
  use OpenGuides::Template;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $wiki = OpenGuides::Utils-&gt;make_wiki_object( config =&gt; $config );
  print OpenGuides::Template-&gt;output( wiki     =&gt; $wiki,
                                      config   =&gt; $config,
                                      template =&gt; "node.tt",
                                      vars     =&gt; { foo =&gt; "bar" }
  );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>output</b></dt> 
<dd> <pre>  print OpenGuides::Template-&gt;output( wiki         =&gt; $wiki,
                                      config       =&gt; $config,
                                      template     =&gt; &quot;node.tt&quot;,
                                      content_type =&gt; &quot;text/html&quot;,
                                      cookies      =&gt; $cookie,
                                      vars         =&gt; {foo =&gt; &quot;bar&quot;},
                                      noheaders    =&gt; 1
  );
    </pre> <p>Returns everything you need to send to STDOUT, including the Content-Type: header. Croaks unless &quot;template&quot; is supplied.</p> <p>The config object and variables supplied in &quot;vars&quot; are passed through to the template specified. Additional Template Toolkit variables are automatically set and passed through as well, as described below. <b>Note:</b> variables set in &quot;vars&quot; will over-ride any variables of the same name in the config object or the user cookies.</p> </dd>
</dl> <ul> <li>&quot;openguides_version&quot;</li> <li>&quot;site_name&quot;</li> <li>&quot;cgi_url&quot;</li> <li>&quot;full_cgi_url&quot;</li> <li>&quot;enable_page_deletion&quot; (gets set to true or false - defaults to false)</li> <li>&quot;contact_email&quot;</li> <li>&quot;stylesheet&quot;</li> <li>&quot;home_link&quot;</li> <li>&quot;formatting_rules_link&quot; (unless &quot;omit_formatting_link&quot; is set in user cookie)</li> <li>&quot;navbar_on_home_page&quot;</li> <li>&quot;home_name&quot;</li> <li>&quot;gmaps_api_key&quot;</li> <li>&quot;licence_name&quot;</li> <li>&quot;licence_url&quot;</li> <li>&quot;licence_info_url&quot;</li> <li>&quot;prefs&quot; (the preferences from the user cookie)</li>
</ul> <p>If &quot;node&quot; is supplied:</p>
<ul> <li>&quot;node_name&quot;</li> <li>&quot;node_param&quot; (the node name escaped for use in URLs)</li>
</ul> <p>Content-Type: defaults to &quot;text/html&quot; and is omitted if the &quot;content_type&quot; arg is explicitly set to the blank string.</p>
<p>However, what you more often need is the &quot;noheaders&quot; option, which suppresses all HTTP headers, not just the Content-Type.</p>
<p>The HTTP response code may be explictly set with the &quot;http_status&quot; arg.</p> <dl> 
<dt><b>extract_metadata_vars</b></dt> 
<dd> <pre>  my %node_data = $wiki-&gt;retrieve_node( &quot;Home Page&quot; );
  my %metadata_vars = OpenGuides::Template-&gt;extract_metadata_vars(
                          wiki     =&gt; $wiki,
                          config   =&gt; $config,
                          metadata =&gt; $node_data{metadata}
                      );
  # -- or --
  my %metadata_vars = OpenGuides::Template-&gt;extract_metadata_vars(
                          wiki     =&gt; $wiki,
                          config   =&gt; $config,
                          cgi_obj  =&gt; $q
                      );
  # -- then --
  print OpenGuides::Template-&gt;output(
            wiki     =&gt; $wiki,
            config   =&gt; $config,
            template =&gt; &quot;node.tt&quot;,
            vars     =&gt; { foo =&gt; &quot;bar&quot;,
                          %metadata_vars }
        );
    </pre> <p>Picks out things like categories, locales, phone number etc from EITHER the metadata hash returned by Wiki::Toolkit OR the query parameters in a CGI object, and packages them nicely for passing to templates or storing in Wiki::Toolkit datastore. If you supply both &quot;metadata&quot; and &quot;cgi_obj&quot; then &quot;metadata&quot; will take precedence, but don't do that.</p> <p>The variables &quot;dist_field&quot;, &quot;coord_field_1&quot;, &quot;coord_field_1_name&quot;, &quot;coord_field_1_value&quot;, &quot;coord_field_2&quot;, &quot;coord_field_2_name&quot;, and &quot;coord_field_2_value&quot;, which are used to create various forms, will only be set if <i>either</i> &quot;metadata&quot; is supplied <i>or</i> &quot;set_coord_field_vars&quot; is true, to prevent these values from being stored in the database on a node commit.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 2003-2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
