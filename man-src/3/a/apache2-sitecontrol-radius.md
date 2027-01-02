---
title: "Apache2::SiteControl::Radius(3)"
name: "apache2-sitecontrol-radius"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-radius/"
description: "Apache2::SiteControl::Radius – Raduis authentication module for SiteControl"
---

<p>Apache2::SiteControl::Radius – Raduis authentication module for SiteControl</p> <h2>SYNOPSIS</h2>
<p>In Apache/mod_perl's configuration:</p><pre><code>   PerlModule Apache2::SiteControl
   &lt;Location /sample&gt;
   ...
      PerlSetVar SiteControlMethod Apache2::SiteControl::Radius
   ...
   &lt;/Location&gt;
   &lt;FilesMatch "\.pl$"&gt;
    ...
    PerlSetVar RadiusSiteControlHost "localhost"
    PerlSetVar RadiusSiteControlSecret "mysecret"
    ...
   &lt;/FilesMatch&gt;
   &lt;Location /SampleLogin&gt;
    ...
      PerlSetVar RadiusSiteControlHost "localhost"
      PerlSetVar RadiusSiteControlSecret "mysecret"
    ...
   &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Apache2::SiteControl::Radius uses Authen::Radius to do the actual authentication of login attempts for the SiteControl system. See the SiteControl documentation for a complete apache configuration example. The synopsis above shows the configuration parameters for the radius module only, which is not a stand-alone thing.</p>
<p>The proper variables for the apache configuration of this modules are shown in the synopsis above. You must set the radius host and shared secret in all sections that will use the SiteControl system for authentication.</p> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p>
