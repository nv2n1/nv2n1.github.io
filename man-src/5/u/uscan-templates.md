---
title: "uscan-templates(5)"
name: "uscan-templates"
section: "5"
letter: "u"
url: "/docs/linux/man/5-uscan-templates/"
description: "uscan-templates – Available templates for uscan(1)."
---

<p>uscan-templates – Available templates for <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</p> <h2>USING TEMPLATES</h2>
<p>Templates simplify the <b>debian/watch</b> file. You just have to indicate the template to use and the specific arguments. Example:</p>

<pre>  Version: 5
  Template: GitHub
  Dist: https://github.com/guimard/llng-docker
</pre>
<p>Or:</p>

<pre>  Version: 5
  Template: GitHub
  Owner: guimard
  Project: llng-docker
</pre>
<p>Other parameters can be added as usual. Example:</p>

<pre>  Version: 5
  Template: GitHub
  Owner: guimard
  Project: llng-docker
  Version-Mangle: auto
</pre> <h2>AVAILABLE TEMPLATES</h2>
<p>Here is the list of available templates:</p>
<ul> <li>&quot;Bioconductor&quot;</li> <li>&quot;CRAN&quot;</li> <li>&quot;GitHub&quot;</li> <li>&quot;GitLab&quot;</li> <li>&quot;Metacpan&quot;</li> <li>&quot;Npmregistry&quot;</li> <li>&quot;Pypi&quot;</li>
</ul> <h3>Bioconductor</h3>
<p>This template fetches a Bioconductor R package's source from bioconductor.org, the main mirror.</p>
<p><i>Specific parameters</i></p>
<dl> 
<dt>•</dt> 
<dd><b>Package</b>: name of the package.</dd>
</dl>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: Bioconductor
  Package: IRanges
</pre> <h3>CRAN</h3>
<p>This template fetches a CRAN (Complete R Archive Network) package's source from cran.r-project.org, the main mirror.</p>
<p><i>Specific parameters</i></p>
<dl> 
<dt>•</dt> 
<dd><b>Package</b>: name of the package.</dd>
</dl>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: CRAN
  Package: vegan
</pre> <h3>GitHub</h3>
<p>This template uses GitHub API to find archives to download.</p>
<p><i>Specific parameters</i></p>
<ul> <li><b>Dist</b>: URL to the project</li> <li><b>Owner</b> <i>&lt;owner&gt;</i> (ignored if &quot;Dist&quot; is used)</li> <li><b>Project</b> <i>&lt;project&gt;</i> (ignored if &quot;Dist&quot; is used)</li> <li><b>Release-Only</b> <i>&lt;yes&gt;</i>: when set, search only in &quot;/releases&quot; instead of &quot;/tags&quot;</li> <li><b>Version-Type</b> <i>(default: </i><b><i>ANY_VERSION</i></b><i>)</i>: by default, templates use <b>ANY_VERSION</b> macro to find valid version. You can override this here using a valid macro name <i>(ANY_VERSION or STABLE_VERSION or SEMANTIC_VERSION)</i></li> <li><b>Custom-Version</b> <i>(capturing version regexp)</i>: Use a custom version regexp. Syntax is the same used for versions in <b>Matching-Pattern</b>. Example:  <pre>  Custom-Version: v(0\.7\.\d+)
    </pre> <p>This parameter takes precedence over <b>Version-Type</b> and can use its valid macro names, like in</p>  <pre>  Custom-Version: version_@ANY_VERSION@
    </pre> </li>
</ul>
<p><i>Example</i></p>
<p>Using the <b>Dist</b> parameter:</p>

<pre>  Version: 5
  Template: GitHub
  Dist: https://github.com/guimard/llng-docker
</pre>
<p>Using the <b>Owner</b> and <b>Project</b> parameters:</p>

<pre>  Version: 5
  Template: GitHub
  Owner: guimard
  Project: llng-docker
</pre> <h3>GitLab</h3>
<p>This template uses <b>Mode: gitlab</b> to download package.</p>
<p><i>Specific parameters</i></p>
<ul> <li><b>Dist</b>: URL to the project</li> <li><b>Release-Only</b> <i>&lt;yes&gt;</i>: when set, search only in &quot;/releases&quot; instead of &quot;/tags&quot;</li> <li><b>Version-Type</b> <i>(default: </i><b><i>ANY_VERSION</i></b><i>)</i>: by default, templates use <b>ANY_VERSION</b> macro to find valid version. You can override this here using a valid macro name <i>(ANY_VERSION or STABLE_VERSION or SEMANTIC_VERSION)</i></li> <li><b>Custom-Version</b> <i>(capturing version regexp)</i>: Use a custom version regexp. Syntax is the same used for versions in <b>Matching-Pattern</b>. Example:  <pre>  Custom-Version: v(0\.7\.\d+)
    </pre> <p>This parameter takes precedence over <b>Version-Type</b> and can use its valid macro names, like in</p>  <pre>  Custom-Version: version_@ANY_VERSION@
    </pre> </li>
</ul>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: GitLab
  Dist: https://salsa.debian.org/debian/devscripts
</pre> <h3>Metacpan</h3>
<p>This template uses <b>MetaCPAN::Client</b>(3pm) to download package.</p>
<p><i>Specific parameters</i></p>
<ul> <li><b>Dist</b>: distribution name <i>(with &quot;::&quot; or &quot;-&quot;)</i></li> <li><b>Version-Type</b> <i>(default: </i><b><i>ANY_VERSION</i></b><i>)</i>: by default, templates use <b>ANY_VERSION</b> macro to find valid version. You can override this here using a valid macro name <i>(ANY_VERSION or STABLE_VERSION or SEMANTIC_VERSION)</i></li> <li><b>Maturity</b> <i>(default: </i><b><i>released</i></b><i>)</i>: kind of CPAN releases to consider. Developer releases <i>(versions containing a </i><b><i>_</i></b><i>, archives with a</i> <i></i><b><i>-TRIAL</i></b><i> suffix, ...)</i> are skipped by default. Set it to <b>developer</b> to look only at them, or to <b>any</b> to look at all releases. See <b>debian-watch</b>(5).</li>
</ul>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: Metacpan
  Dist: MetaCPAN-Client
</pre> <h3>Npmregistry</h3>
<p><i>Specific parameters</i></p>
<ul> <li><b>Dist</b>: distribution name</li> <li><b>Version-Type</b> <i>(default: </i><b><i>ANY_VERSION</i></b><i>)</i>: by default, templates use <b>ANY_VERSION</b> macro to find valid version. You can override this here using a valid macro name <i>(ANY_VERSION or STABLE_VERSION or SEMANTIC_VERSION)</i></li>
</ul>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: Npmregistry
  Dist: @lemonldapng/handler
</pre> <h3>Pypi</h3>
<p>This template uses pypi.debian.net to download the tarball.</p>
<p><i>Specific parameters</i></p>
<ul> <li><b>Dist</b>: name of the project</li> <li><b>Version-Type</b> <i>(default: </i><b><i>ANY_VERSION</i></b><i>)</i>: by default, templates use <b>ANY_VERSION</b> macro to find valid version. You can override this here using a valid macro name <i>(ANY_VERSION or STABLE_VERSION or SEMANTIC_VERSION)</i></li>
</ul>
<p><i>Example</i></p>

<pre>  Version: 5
  Template: Pypi
  Dist: bitbox02
</pre> <h2>Adding templates</h2>
<p>If you want to add a template in uscan, you can find the documentation here:</p>

<pre>  $ perldoc /usr/share/perl5/Devscripts/Uscan/Templates.pod
</pre>
<p>Then build a merge-request into the devscripts project &lt;https://salsa.debian.org/debian/devscripts&gt;.</p> <h2>Authors</h2>
<dl> 
<dt>•</dt> 
<dd>Xavier Guimard &lt;yadd@debian.org&gt;</dd>
</dl>
