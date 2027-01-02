---
title: "dsc-psl-convert(1)"
name: "dsc-psl-convert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsc-psl-convert/"
description: "dsc-psl-convert – Convert Public Suffix List (PSL) to DSC TLD List"
---

<p>dsc-psl-convert – Convert Public Suffix List (PSL) to DSC TLD List</p> <h2>SYNOPSIS</h2>
<pre><code>dsc-psl-convert [ options ] [ PSL file ]</code></pre><h2>DESCRIPTION</h2>
<p>Convert Public Suffix List (PSL) to DSC TLD List (stdout).</p>
<p>If the PSL is not specified then it will use the one installed on the system, for example on Debian/Ubuntu the package publicsuffix will be installed in /usr/share/publicsuffix.</p>
<p>If &quot;-&quot; is given as file then it will read from stdin.</p>
<p>The PSL can also be downloaded from https://publicsuffix.org/ .</p>
<p>The PSL will be converted to the TLD list format (see dsc.conf(5)) as follows:</p> <dl> 
<dt>* Exceptions (!name) are ignored</dt> 
 
<dt>* Singel label suffixes are ignored</dt> 
 
<dt>* Wildcards (*.) are removed before processing</dt> 
 
<dt>* All labels will be encoded in IDN/punycode</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Include all names found in the PSL file. Default is to stop after ICANN domains (===END ICANN DOMAINS===).</dd> 
<dt><b>--no-skip-idna-err</b></dt> 
<dd>Report errors when trying to convert international domain names into ASCII (punycode). Default is to ignore these errors.</dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show help and exit.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The output format that is used for DSC's <i>tld_list</i> conf option is simply one line per suffix. It also supports commenting out an entry with #.</p>
<p>For example:</p>

<pre>  co.uk
  net.au
  #net.cn
</pre> <h2>EXAMPLE SETUP</h2>
<p>This example fetches the Public Suffix List and converts it in-place to a DSC TLD list, stores it in /etc/dsc and configures DSC to use that.</p>

<pre>  wget -O - https://publicsuffix.org/list/public_suffix_list.dat | \
    dsc-psl-convert - &gt; /etc/dsc/tld.list
  echo &quot;tld_list /etc/dsc/tld.list;&quot; &gt;&gt; /etc/dsc/dsc.conf
</pre> <h2>SEE ALSO</h2>
<p>dsc(1), dsc.conf(5)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dsc/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
