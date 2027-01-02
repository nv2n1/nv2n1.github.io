---
title: "OpenGuides::Config(3)"
name: "openguides-config"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-config/"
description: "OpenGuides::Config – Handle OpenGuides configuration variables."
---

<p>OpenGuides::Config – Handle OpenGuides configuration variables.</p> <h2>DESCRIPTION</h2>
<p>Does config stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
    </pre> <p>Initialises itself from the config file specified and environment variables of the form OPENGUIDES_CONFIG_READ_ONLY. Variables which are not set in that file, and which have sensible defaults, will be initialised as described below in ACCESSORS; others will be given a value of &quot;undef&quot;.</p>  <pre>  my $config = OpenGuides::Config-&gt;new( vars =&gt; { dbname =&gt; &quot;foo&quot; } );
    </pre> <p>As above but gets variables from a supplied hashref instead.</p> </dd>
</dl> <h2>ACCESSORS</h2>
<p>Each of the accessors described below is read-write. Additionally, for each of them, there is also a read-write accessor called, for example, &quot;dbname__qu&quot;. This will contain an English-language question suitable for asking for a value for that variable. You shouldn't write to them, but this is not enforced.</p>
<p>The defaults mentioned below are those which are applied when &quot;-&gt;new&quot; is called, to variables which are not supplied in the config file.</p>
<ul> <li>dbname</li> <li>dbuser</li> <li>dbpass</li> <li>dbhost</li> <li>dbport</li> <li>dbencoding</li> <li>script_name (default: &quot;wiki.cgi&quot;)</li> <li>install_directory (default: &quot;/usr/lib/cgi-bin/openguides/&quot;)</li> <li>script_url (this is constrained to always end in &quot;/&quot;)</li> <li>custom_lib_path</li> <li>use_plucene (default: true)</li> <li>use_lucy (default: false)</li> <li>search_content_munger_module</li> <li>indexing_directory (default: &quot;/usr/lib/cgi-bin/openguides/indexes&quot;)</li> <li>enable_page_deletion (default: false)</li> <li>admin_pass (default: &quot;Change This!&quot;)</li> <li>stylesheet_url</li> <li>site_name (default: &quot;Unconfigured OpenGuides site&quot;)</li> <li>navbar_on_home_page (default: true)</li> <li>recent_changes_on_home_page (default: true)</li> <li>random_page_omits_locales (default: false)</li> <li>random_page_omits_categories (default: false)</li> <li>content_above_navbar_in_html (default: false)</li> <li>home_name (default: &quot;Home&quot;)</li> <li>site_desc (default: &quot;A default configuration of OpenGuides&quot;)</li> <li>default_city (default: &quot;London&quot;)</li> <li>default_country (default: &quot;United Kingdom&quot;)</li> <li>default_language (default: &quot;en&quot;)</li> <li>http_charset</li> <li>contact_email</li> <li>formatting_rules_node (default: &quot;Text Formatting Examples&quot;)</li> <li>formatting_rules_link (default: &quot;http://openguides.org/text_formatting&quot;</li> <li>backlinks_in_title (default: false)</li> <li>geo_handler (default: 1)</li> <li>ellipsoid (default: &quot;WGS-84&quot;)</li> <li>use_leaflet</li> <li>gmaps_api_key</li> <li>centre_long</li> <li>centre_lat</li> <li>default_gmaps_zoom</li> <li>default_gmaps_search_zoom</li> <li>show_gmap_in_node_display</li> <li>force_wgs84</li> <li>google_analytics_key</li> <li>licence_name</li> <li>licence_url</li> <li>licence_info_url</li> <li>spam_detector_module</li> <li>host_checker_module</li> <li>custom_macro_module</li> <li>static_path</li> <li>static_url (this is constrained to always end in &quot;/&quot;)</li> <li>send_moderation_notifications</li> <li>moderate_whitelist</li> <li>website_link_max_chars (default: 25)</li> <li>read_only</li> <li>responsive</li>
</ul> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2004-2020 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>The OpenGuides distribution is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>OpenGuides</p>
