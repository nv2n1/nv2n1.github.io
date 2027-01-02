---
title: "OpenGuides(3)"
name: "openguides"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides/"
description: "OpenGuides – A complete web application for managing a collaboratively-written guide to a city or town."
---

<p>OpenGuides – A complete web application for managing a collaboratively-written guide to a city or town.</p> <h2>DESCRIPTION</h2>
<p>The OpenGuides software provides the framework for a collaboratively-written city guide. It is similar to a wiki but provides somewhat more structured data storage allowing you to annotate wiki pages with information such as category, location, and much more. It provides searching facilities including &quot;find me everything within a certain distance of this place&quot;. Every page includes a link to a machine-readable (RDF) version of the page.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
  my $guide = OpenGuides-&gt;new( config =&gt; $config );
    </pre> </dd> 
<dt><b>wiki</b></dt> 
<dd>An accessor, returns the underlying Wiki::Toolkit object.</dd> 
<dt><b>config</b></dt> 
<dd>An accessor, returns the underlying OpenGuides::Config object.</dd> 
<dt><b>locator</b></dt> 
<dd>An accessor, returns the underlying Wiki::Toolkit::Plugin::Locator::UK object.</dd> 
<dt><b>differ</b></dt> 
<dd>An accessor, returns the underlying Wiki::Toolkit::Plugin::Diff object.</dd> 
<dt><b>display_node</b></dt> 
<dd> <pre>  # Print node to STDOUT.
  $guide-&gt;display_node(
                          id      =&gt; &quot;Calthorpe Arms&quot;,
                          version =&gt; 2,
                      );
  # Or return output as a string (useful for writing tests).
  $guide-&gt;display_node(
                          id            =&gt; &quot;Calthorpe Arms&quot;,
                          return_output =&gt; 1,
                      );
  # Return output as a string with HTTP headers omitted (for tests).
  $guide-&gt;display_node(
                          id            =&gt; &quot;Calthorpe Arms&quot;,
                          return_output =&gt; 1,
                          noheaders     =&gt; 1,
                      );
  # Or return the hash of variables that will be passed to the template
  # (not including those set additionally by OpenGuides::Template).
  $guide-&gt;display_node(
                          id             =&gt; &quot;Calthorpe Arms&quot;,
                          return_tt_vars =&gt; 1,
                      );
    </pre> <p>If &quot;version&quot; is omitted then it will assume you want the latest version.</p> <p>Note that if you pass the &quot;return_output&quot; parameter, and your node is a redirecting node, this method will fake the redirect and return the output that will actually end up in the user's browser. If instead you want to see the HTTP headers that will be printed in order to perform the redirect, pass the &quot;intercept_redirect&quot; parameter as well. The &quot;intercept_redirect&quot; parameter has no effect if the node isn't a redirect, or if the &quot;return_output&quot; parameter is omitted.</p> <p>(At the moment, &quot;return_tt_vars&quot; acts as if the &quot;intercept_redirect&quot; parameter was passed.)</p> <p>The &quot;noheaders&quot; parameter only takes effect if &quot;return_output&quot; is true and &quot;intercept_redirect&quot; is false or omitted.</p> <p>If you have specified the &quot;host_checker_module&quot; option in your &quot;wiki.conf&quot;, this method will attempt to call the &lt;blacklisted_host&gt; method of that module to determine whether the host requesting the node has been blacklisted. If this method returns true, then the &quot;blacklisted_host.tt&quot; template will be used to display an error message.</p> <p>The &quot;blacklisted_host&quot; method will be passed a scalar containing the host's IP address.</p> </dd> 
<dt><b>display_random_page</b></dt> 
<dd> <pre>  $guide-&gt;display_random_page;
    </pre> <p>Display a random page. As with other methods, the &quot;return_output&quot; parameter can be used to return the output instead of printing it to STDOUT. You can also restrict it to a given category and/or locale by supplying appropriate parameters:</p>  <pre>  $guide-&gt;display_random_page(
                               category =&gt; &quot;pubs&quot;,
                               locale   =&gt; &quot;bermondsey&quot;,
                             );
    </pre> <p>The values of these parameters are case-insensitive.</p> <p>You can make sure this method never returns pages that are themselves categories and/or locales by setting &quot;random_page_omits_categories&quot; and/or &quot;random_page_omits_locales&quot; in your wiki.conf.</p> </dd> 
<dt><b>display_edit_form</b></dt> 
<dd> <pre>  $guide-&gt;display_edit_form(
                             id =&gt; &quot;Vivat Bacchus&quot;,
                             vars =&gt; \%vars,
                             content =&gt; $content,
                             metadata =&gt; \%metadata,
                             checksum =&gt; $checksum
                           );
    </pre> <p>Display an edit form for the specified node. As with other methods, the &quot;return_output&quot; parameter can be used to return the output instead of printing it to STDOUT.</p> <p>If this is to redisplay an existing edit, the content, metadata and checksum may be supplied in those arguments</p> <p>Extra template variables may be supplied in the vars argument</p> </dd> 
<dt><b>preview_edit</b></dt> 
<dd> <pre>  $guide-&gt;preview_edit(
                        id      =&gt; &quot;Vivat Bacchus&quot;,
                        cgi_obj =&gt; $q,
                      );
    </pre> <p>Preview the edited version of the specified node. As with other methods, the &quot;return_output&quot; parameter can be used to return the output instead of printing it to STDOUT.</p> </dd> 
<dt><b>display_prefs_form</b></dt> 
<dd> <pre>  $guide-&gt;display_prefs_form;
    </pre> <p>Displays a form that lets the user view and set their preferences. The &quot;return_output&quot; and &quot;return_tt_vars&quot; parameters can be used to return the output or template variables, instead of printing the output to STDOUT. The &quot;noheaders&quot; parameter can also be used in conjunction with &quot;return_output&quot;, if you wish to omit all HTTP headers.</p> </dd> 
<dt><b>display_recent_changes</b></dt> 
<dd> <pre>  $guide-&gt;display_recent_changes;
    </pre> <p>As with other methods, the &quot;return_output&quot; parameter can be used to return the output instead of printing it to STDOUT.</p> </dd> 
<dt><b>display_diffs</b></dt> 
<dd> <pre>  $guide-&gt;display_diffs(
                           id            =&gt; &quot;Home Page&quot;,
                           version       =&gt; 6,
                           other_version =&gt; 5,
                       );
  # Or return output as a string (useful for writing tests).
  my $output = $guide-&gt;display_diffs(
                                        id            =&gt; &quot;Home Page&quot;,
                                        version       =&gt; 6,
                                        other_version =&gt; 5,
                                        return_output =&gt; 1,
                                    );
  # Or return the hash of variables that will be passed to the template
  # (not including those set additionally by OpenGuides::Template).
  my %vars = $guide-&gt;display_diffs(
                                      id             =&gt; &quot;Home Page&quot;,
                                      version        =&gt; 6,
                                      other_version  =&gt; 5,
                                      return_tt_vars =&gt; 1,
                                  );
    </pre> </dd> 
<dt><b>find_within_distance</b></dt> 
<dd> <pre>  $guide-&gt;find_within_distance(
                                  id =&gt; $node,
                                  metres =&gt; $q-&gt;param(&quot;distance_in_metres&quot;)
                              );
    </pre> </dd> 
<dt><b>show_backlinks</b></dt> 
<dd> <pre>  $guide-&gt;show_backlinks( id =&gt; &quot;Calthorpe Arms&quot; );
    </pre> <p>As with other methods, parameters &quot;return_tt_vars&quot; and &quot;return_output&quot; can be used to return these things instead of printing the output to STDOUT.</p> </dd> 
<dt><b>show_index</b></dt> 
<dd> <pre>  # Show everything in Category: Pubs.
  $guide-&gt;show_index(
                        cat =&gt; &quot;pubs&quot;,
                    );
  # Show all pubs in Holborn.
  $guide-&gt;show_index(
                        cat =&gt; &quot;pubs&quot;,
                        loc =&gt; &quot;holborn&quot;,
                    );
  # RDF version of things in Locale: Holborn.
  $guide-&gt;show_index(
                        loc  =&gt; &quot;Holborn&quot;,
                        format =&gt; &quot;rdf&quot;,
                    );
  # RSS / Atom version (recent changes style).
  $guide-&gt;show_index(
                        loc    =&gt; &quot;Holborn&quot;,
                        format =&gt; &quot;rss&quot;,
                    );
  # Or return output as a string (useful for writing tests).
  $guide-&gt;show_index(
                        cat           =&gt; &quot;pubs&quot;,
                        return_output =&gt; 1,
                    );
  # Return output as a string with HTTP headers omitted (for tests).
  $guide-&gt;show_index(
                        cat           =&gt; &quot;pubs&quot;,
                        return_output =&gt; 1,
                        noheaders     =&gt; 1,
                    );
  # Or return the template variables (again, useful for writing tests).
  $guide-&gt;show_index(
                        cat            =&gt; &quot;pubs&quot;,
                        format         =&gt; &quot;map&quot;
                        return_tt_vars =&gt; 1,
                    );
    </pre> <p>If neither &quot;cat&quot; or &quot;loc&quot; is supplied, then all pages will be returned.</p> <p>The recommended format of parameters to this method changed to the above in version 0.67 of OpenGuides, though older invocations are still supported and will redirect to the new URL format.</p> <p>If you pass the &quot;return_output&quot; or &quot;return_tt_vars&quot; parameters, and a redirect is required, this method will fake the redirect and return the output/variables that will actually end up being viewed by the user. If instead you want to see the HTTP headers that will be printed in order to perform the redirect, pass the &quot;intercept_redirect&quot; parameter as well.</p> <p>The &quot;intercept_redirect&quot; parameter has no effect if no redirect is required, or if the &quot;return_output&quot;/&quot;return_tt_vars&quot; parameter is omitted.</p> <p>The &quot;noheaders&quot; parameter only takes effect if &quot;return_output&quot; is true and &quot;intercept_redirect&quot; is false or omitted.</p> </dd> 
<dt><b>show_metadata</b></dt> 
<dd> <pre>  $guide-&gt;show_metadata();
  $guide-&gt;show_metadata(type =&gt; &quot;category&quot;);
  $guide-&gt;show_metadata(type =&gt; &quot;category&quot;, format =&gt; &quot;json&quot;);
    </pre> <p>Lists all metadata types, or all metadata values of a given type. Useful for programatically discovering a guide.</p> <p>As with other methods, parameters &quot;return_tt_vars&quot; and &quot;return_output&quot; can be used to return these things instead of printing the output to STDOUT.</p> </dd> 
<dt><b>list_all_versions</b></dt> 
<dd> <pre>  $guide-&gt;list_all_versions ( id =&gt; &quot;Home Page&quot; );
  # Or return output as a string (useful for writing tests).
  $guide-&gt;list_all_versions (
                                id            =&gt; &quot;Home Page&quot;,
                                return_output =&gt; 1,
                            );
  # Or return the hash of variables that will be passed to the template
  # (not including those set additionally by OpenGuides::Template).
  $guide-&gt;list_all_versions (
                                id             =&gt; &quot;Home Page&quot;,
                                return_tt_vars =&gt; 1,
                            );
    </pre> </dd> 
<dt><b>get_feed_and_content_type</b></dt> 
<dd>Fetch the OpenGuides feed object, and the output content type, for the supplied feed type. <p>Handles all the setup for the OpenGuides feed object.</p> </dd> 
<dt><b>display_feed</b></dt> 
<dd> <pre>  # Last ten non-minor edits to Hammersmith pages in RSS 1.0 format
  $guide-&gt;display_feed(
                         feed_type          =&gt; 'rss',
                         feed_listing       =&gt; 'recent_changes',
                         items              =&gt; 10,
                         ignore_minor_edits =&gt; 1,
                         locale             =&gt; &quot;Hammersmith&quot;,
                     );
  # All edits bob has made to pub pages in the last week in Atom format
  $guide-&gt;display_feed(
                         feed_type    =&gt; 'atom',
                         feed_listing =&gt; 'recent_changes',
                         days         =&gt; 7,
                         username     =&gt; &quot;bob&quot;,
                         category     =&gt; &quot;Pubs&quot;,
                     );
    </pre> <p>&quot;feed_type&quot; is a mandatory parameter. Supported values at present are &quot;rss&quot; and &quot;atom&quot;.</p> <p>&quot;feed_listing&quot; is a mandatory parameter. Supported values at present are &quot;recent_changes&quot;. (More values are coming soon though!)</p> <p>As with other methods, the &quot;return_output&quot; parameter can be used to return the output instead of printing it to STDOUT.</p> </dd> 
<dt><b>display_about</b></dt> 
<dd> <pre>                print $guide-&gt;display_about(format =&gt; &quot;rdf&quot;);
    </pre> <p>Displays static 'about' information in various format. Defaults to HTML.</p> </dd> 
<dt><b>commit_node</b></dt> 
<dd> <pre>  $guide-&gt;commit_node(
                         id      =&gt; $node,
                         cgi_obj =&gt; $q,
                     );
    </pre> <p>As with other methods, parameters &quot;return_tt_vars&quot; and &quot;return_output&quot; can be used to return these things instead of printing the output to STDOUT.</p> <p>If you have specified the &quot;spam_detector_module&quot; option in your &quot;wiki.conf&quot;, this method will attempt to call the &lt;looks_like_spam&gt; method of that module to determine whether the edit is spam. If this method returns true, then the &quot;spam_detected.tt&quot; template will be used to display an error message.</p> <p>The &quot;looks_like_spam&quot; method will be passed a datastructure containing content and metadata.</p> <p>The geographical data that you should provide in the CGI object depends on the handler you chose in &quot;wiki.conf&quot;.</p> </dd>
</dl> <ul> <li><b>British National Grid</b> - provide either &quot;os_x&quot; and &quot;os_y&quot; or &quot;latitude&quot; and &quot;longitude&quot;; whichever set of data you give, it will be converted to the other and both sets will be stored.</li> <li><b>Irish National Grid</b> - provide either &quot;osie_x&quot; and &quot;osie_y&quot; or &quot;latitude&quot; and &quot;longitude&quot;; whichever set of data you give, it will be converted to the other and both sets will be stored.</li> <li><b>UTM ellipsoid</b> - provide &quot;latitude&quot; and &quot;longitude&quot;; these will be converted to easting and northing and both sets of data will be stored.</li>
</ul> 
<dl> 
<dt><b>_autoCreateCategoryLocale</b></dt> 
<dd> <pre>  $guide-&gt;_autoCreateCategoryLocale(
                         id       =&gt; &quot;FAQ&quot;,
                         metadata =&gt; \%metadata,
                     );
    </pre> <p>When a new node is added, or a previously un-moderated node is moderated, identifies if any of its Categories or Locales are missing, and creates them.</p> <p>Guide admins can control the text that gets put into the content field of the autocreated node by putting it in custom_autocreate_content.tt in their custom templates directory. The following TT variables will be available to the template:</p> </dd>
</dl> <ul> <li>index_type (e.g. &quot;Category&quot;)</li> <li>index_value (e.g. &quot;Vegan-friendly&quot;)</li> <li>node_name (e.g. &quot;Category Vegan-Friendly&quot;)</li>
</ul> <p>(Note capitalisation - index_value is what they typed in to the form, and node_name is the fully free-upper-ed name of the autocreated node.)</p>
<p>For nodes not requiring moderation, should be called on writing the node For nodes requiring moderation, should only be called on moderation</p> <dl> 
<dt><b>delete_node</b></dt> 
<dd> <pre>  $guide-&gt;delete_node(
                         id       =&gt; &quot;FAQ&quot;,
                         version  =&gt; 15,
                         password =&gt; &quot;beer&quot;,
                     );
    </pre> <p>&quot;version&quot; is optional - if it isn't supplied then all versions of the node will be deleted; in other words the node will be entirely removed.</p> <p>If &quot;password&quot; is not supplied then a form for entering the password will be displayed.</p> <p>As with other methods, parameters &quot;return_tt_vars&quot; and &quot;return_output&quot; can be used to return these things instead of printing the output to STDOUT.</p> </dd> 
<dt><b>set_node_moderation</b></dt> 
<dd> <pre>  $guide-&gt;set_node_moderation(
                         id       =&gt; &quot;FAQ&quot;,
                         password =&gt; &quot;beer&quot;,
                         moderation_flag =&gt; 1,
                     );
    </pre> <p>Sets the moderation needed flag on a node, either on or off.</p> <p>If &quot;password&quot; is not supplied then a form for entering the password will be displayed.</p> </dd> 
<dt><b>moderate_node</b></dt> 
<dd> <pre>  $guide-&gt;moderate_node(
                         id       =&gt; &quot;FAQ&quot;,
                         version  =&gt; 12,
                         password =&gt; &quot;beer&quot;,
                     );
    </pre> <p>Marks a version of a node as moderated. Will also auto-create and Locales and Categories for the newly moderated version.</p> <p>If &quot;password&quot; is not supplied then a form for entering the password will be displayed.</p> </dd> 
<dt><b>show_missing_metadata</b></dt> 
<dd>Search for nodes which don't have a certain kind of metadata. Excludes nodes which are pure redirects, and optionally also excludes locales and categories.</dd> 
<dt><b>revert_user_interface</b></dt> 
<dd>If &quot;password&quot; is not supplied then a form for entering the password will be displayed, along with a list of all the edits the user made. <p>If the password is given, will delete all of these versions.</p> </dd> 
<dt><b>display_admin_interface</b></dt> 
<dd>Fetch everything we need to display the admin interface, and passes it off <br/> to the template</dd>
</dl> <h2>BUGS AND CAVEATS</h2>
<p>UTF8 data are currently not handled correctly throughout.</p>
<p>Other bugs are documented at &lt;https://github.com/OpenGuides/OpenGuides/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>The Randomness Guide to London, at &lt;http://london.randomness.org.uk/&gt;, the largest OpenGuides site.</li> <li>The list of live OpenGuides installs at &lt;http://openguides.org/&gt;.</li> <li>Wiki::Toolkit, the Wiki toolkit which does the heavy lifting for OpenGuides.</li>
</ul> <h2>FEEDBACK</h2>
<p>If you have a question, a bug report, or a patch, or you're interested in joining the development team, please contact openguides-dev@lists.openguides.org (moderated mailing list, will reach all current developers but you'll have to wait for your post to be approved) or file a bug report at &lt;https://github.com/OpenGuides/OpenGuides/issues&gt;</p> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2020 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>The OpenGuides distribution is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Programming by Dominic Hargreaves, Earle Martin, Kake Pugh, and Ivor Williams. Testing and bug reporting by Billy Abbott, Jody Belka, Kerry Bosworth, Simon Cozens, Cal Henderson, Steve Jolly, and Bob Walker (among others). Much of the Module::Build stuff copied from the Siesta project &lt;http://siesta.unixbeard.net/&gt;</p>
