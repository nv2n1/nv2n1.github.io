---
title: "Config::Model::models::Dpkg::Upstream::Metadata(3)"
name: "config-model-models-dpkg-upstream-metadata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-upstream-metadata/"
description: "Config::Model::models::Dpkg::Upstream::Metadata – Configuration class Dpkg::Upstream::Metadata"
---

<p>Config::Model::models::Dpkg::Upstream::Metadata – Configuration class Dpkg::Upstream::Metadata</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>The upstream metadata file is meant to contain machine-readable metadata about the upstream project, its community and processes.</p>
<p>Information in this file should not be specific to Debian, and be relevant for other distributions as well.</p>
<p>For more details, see &lt;https://dep-team.pages.debian.net/deps/dep12/&gt;</p> <h2>Elements</h2> <h3>Archive</h3>
<p>The name of the large archive that the upstream work is part of, like CPAN. <i> Optional. Type uniline. </i></p> <h3>ASCL-Id</h3>
<p>Identification code in the &lt;http://ascl.net&gt; <i> Optional. Type uniline. </i></p> <h3>Bug-Database</h3>
<p>A URL to the list of known bugs for the project. <i> Optional. Type string. </i></p> <h3>Bug-Submit</h3>
<p>A URL that is the place where new bug reports should be sent. <i> Optional. Type uniline. </i></p> <h3>Cite-As</h3>
<p>The way the authors want their software be cited in publications. The value is a string which might contain a link in valid HTML syntax. (&lt;http://lists.debian.org/debian-science/2012/05/msg00008.html&gt;) <i> Optional. Type uniline. </i></p> <h3>Changelog</h3>
<p>URL to the upstream changelog. <i> Optional. Type uniline. </i></p> <h3>Contact</h3>
<p>Contact should be specified in debian/copyright. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>CPE</h3>
<p>One or more space separated &lt;http://cpe.mitre.org/&gt; values useful to look up relevant CVEs in the &lt;https://nvd.nist.gov/home.cfm&gt; and other CVE sources. See CPEtagPackagesDep for information on how this information can be used. Example: &quot;cpe:/a:ethereal_group:ethereal&quot; <i> Optional. Type uniline. </i></p> <h3>Documentation</h3>
<p>A URL to online documentation. <i> Optional. Type uniline. </i></p> <h3>Donation</h3>
<p>A URL to a donation form (or instructions). <i> Optional. Type uniline. </i></p> <h3>FAQ</h3>
<p>A URL to the online FAQ. <i> Optional. Type uniline. </i></p> <h3>Funding</h3>
<p>One or more sources of funding which have supported this project (e.g. NSF OCI-12345). <i> Optional. Type uniline. </i></p> <h3>Gallery</h3>
<p>A URL to a gallery of pictures made with the program (not screenshots). <i> Optional. Type uniline. </i></p> <h3>Homepage</h3>
<p>Homepage should be specified in debian/control. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Other-References</h3>
<p>A URL to a upstream page containing more references. <i> Optional. Type uniline. </i></p> <h3>Reference</h3>
<p>One or more bibliographic references. The values for the keys are always scalars, and the keys that correspond to standard BibTeX entries must provide the same content. <i> Optional. Type list of node of class Dpkg::Upstream::Metadata::Reference . </i></p> <h3>Registration</h3>
<p>A URL to a registration form (or instructions). This could be registration of bug reporting accounts, registration for counting/contacting users etc. <i> Optional. Type uniline. </i></p> <h3>Registry</h3>
<p>This field shall point to external catalogs/registries of software. The field features an array of &quot;Name (of registry) - Entry (ID of software in that catalog)&quot; pairs. The names and entries shall only be names, not complete URIs, to avoid any bias on mirrors etc. Example: &quot; Registry: - Name: bio.tools Entry: clustalw - Name: OMICtools Entry: OMICS_02562 - Name: SciCrunch Entry: SCR_002909&quot; Valid `Name` entries for Registry are: &lt;https://bio.tools/&gt;, &lt;https://biii.eu/&gt;, &lt;https://omictools.com/&gt;, &lt;https://scicrunch.org/&gt;, &lt;https://bioconda.github.io/&gt;, &lt;https://opam.ocaml.org/&gt; and &lt;https://pypi.org/&gt;. Other channels of conda can be referenced analogously by their name, for instance &lt;https://conda-forge.org/&gt; or &lt;https://anaconda.org/r&gt;, but may not yet be prepared to be interpreted. Special value of &quot;Entry&quot; &quot;NA&quot; means that a catalog/registry is confirmed to not have an entry for this software. <i> Optional. Type list of node of class Dpkg::Upstream::Metadata::Registry . </i></p> <h3>Repository</h3>
<p>URL to a repository containing the upstream sources. <i> Optional. Type uniline. </i></p> <h3>Repository-Browse</h3>
<p>A URL to browse the repository containing the upstream sources. <i> Optional. Type uniline. </i></p> <h3>Screenshots</h3>
<p>One or more URLs to upstream pages containing screenshots (not &quot;screenshots.debian.net&quot;), represented by a scalar or a sequence of scalars. <i> Optional. Type list of uniline. </i></p> <h3>Security-Contact</h3>
<p>Which person, mailing list, forum,… to send security-related messages in the first place. <i> Optional. Type uniline. </i></p> <h3>Upstream-Contact</h3>
<p>Upstream-Contact should be specified in debian/copyright. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Upstream-Name</h3>
<p>Upstream-Name should be specified in debian/copyright. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Webservice</h3>
<p>URL to an web page where the packaged program can also be used. <i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Upstream::Metadata::Reference</li> <li>Config::Model::models::Dpkg::Upstream::Metadata::Registry</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2025, Dominique Dumont</dt> 

</dl>
