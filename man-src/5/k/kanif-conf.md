---
title: "kanif.conf(5)"
name: "kanif-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kanif-conf/"
description: "kanif.conf – configuration file for kanif"
---

<p>kanif.conf – configuration file for kanif</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.kanif.conf, /etc/kanif.conf or /etc/c3.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>kanif.conf</b> is the configuration file for <b>kanif</b>. It is optional and only helps the management of static clusters (configurations that do not change much over time). It mimics the syntax of C3 configuration file.</p>
<p>It is composed of a sequence of one or more cluster definitions. Each cluster definition is made of the word &quot;cluster&quot; followed by the cluster name and, enclosed in a pair of curly braces :</p>
<dl> 
<dt>•</dt> 
<dd>the front node specification. This is either:</dd>
</dl> <ul> <li>a simple hostname which can be reached from the inside of the cluster (compute nodes).</li> <li>two names separated by a colon. The first name is the name used from the outside to log on the front node (not used by <b>kanif</b>). The second is the name used from the cluster compute nodes to reach the front node.</li> <li>an hostname with a colon prepended. This is used for indirect clusters. These are not supported by <b>kanif</b> at this time.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>zero or more compute nodes specifications:</dd>
</dl> <ul> <li>a simple hostname (anything that is not of the following form)</li> <li>an host set made of a prefix, a range and a suffix.</li> <li>an exclude directive that must follow an host set or another exclude directive. This is made of the word &quot;exclude&quot; followed on the same line by either a single number or an interval between brackets. This applies to the range of the preceding host set. If the exclusion is an interval, the separator between the word &quot;exclude&quot; and this exclusion is optional.</li> <li>a dead node. The word &quot;dead&quot; followed by the name of the dead node on the same line.</li>
</ul> 
<p>Notice that all nodes excluded (using exclude directives or dead nodes) will not take part of the deployment, but are still taken into account in cluster ranges when giving machines specifications to <b>kanif</b> (they are kind of placeholders). This is the interest of specifying nodes as dead or excluded rather than dropping them from the definitions.</p> <h2>EXAMPLE</h2>
<pre>  cluster megacluster {         # The # character introduce comments
        megacluster-dev
        megacluster0[1-9]
        megacluster[10-64]
  }
  cluster supercluster {
        super-ext:super-int
        exclude               # The host &quot;exclude&quot;
        super[01-99]
        exclude 02            # &quot;super02&quot; is excluded
        exclude[90-95]        # &quot;super90&quot; to &quot;super95&quot; are excluded
        dead                  # The host &quot;dead&quot;
        dead othernode        # &quot;othernode&quot; is dead
  }
</pre> <h2>SEE ALSO</h2>
<p><b>kanif</b>(1), <b>taktuk</b>(1)</p> <h2>AUTHOR</h2>
<p>The author of <b>kanif</b> and current maintainer of the package is Guillaume Huard. Acknowledgements to Lucas Nussbaum for the idea of the name &quot;kanif&quot;.</p> <h2>COPYRIGHT</h2>
<p><b>kanif</b> is provided under the terms of the GNU General Public License version 2 or later.</p>
