---
title: "facter(8)"
name: "facter"
section: "8"
letter: "f"
url: "/docs/linux/man/8-facter/"
description: "facter – collect and display facts about the current system"
---

<p><b>facter</b> - collect and display facts about the current system</p> <h2>SYNOPSIS</h2>
<pre><code>facter [options] [query] [query] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>facter</b> is a command-line tool that gathers basic facts about nodes (systems) such as hardware details, network settings, OS type and version, and more. These facts are made available as variables in your Puppet manifests and can be used to inform conditional expressions in Puppet.</p>
<p>If no queries are given, then all facts will be returned.</p>
<p>Many of the command line options can also be set via the HOCON config file. This file can also be used to block or cache certain fact groups.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--color</b>:</dt> 

<dd>Enable color output.</dd></dl>
<dl> 
<dt><b>--no-color</b>:</dt> 

<dd>Disable color output.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--config</b>:</dt> 

<dd>The location of the config file.</dd></dl>
<dl> 
<dt><b>--custom-dir</b>:</dt> 

<dd>A directory to use for custom facts.</dd></dl>
<dl> 
<dt><b>-d</b>, <b>--debug</b>:</dt> 

<dd>Enable debug output.</dd></dl>
<dl> 
<dt><b>--external-dir</b>:</dt> 

<dd>A directory to use for external facts.</dd></dl>
<dl> 
<dt><b>--hocon</b>:</dt> 

<dd>Output in Hocon format.</dd></dl>
<dl> 
<dt><b>-j</b>, <b>--json</b>:</dt> 

<dd>Output in JSON format.</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--log-level</b>:</dt> 

<dd>Set logging level. Supported levels are: none, trace, debug, info, warn, error, and fatal.</dd></dl>
<dl> 
<dt><b>--no-block</b>:</dt> 

<dd>Disable fact blocking.</dd></dl>
<dl> 
<dt><b>--no-cache</b>:</dt> 

<dd>Disable loading and refreshing facts from the cache</dd></dl>
<dl> 
<dt><b>--no-custom-facts</b>:</dt> 

<dd>Disable custom facts.</dd></dl>
<dl> 
<dt><b>--no-external-facts</b>:</dt> 

<dd>Disable external facts.</dd></dl>
<dl> 
<dt><b>--no-ruby</b>:</dt> 

<dd>Disable loading Ruby, facts requiring Ruby, and custom facts.</dd></dl>
<dl> 
<dt><b>--trace</b>:</dt> 

<dd>Enable backtraces for custom facts.</dd></dl>
<dl> 
<dt><b>--verbose</b>:</dt> 

<dd>Enable verbose (info) output.</dd></dl>
<dl> 
<dt><b>--show-legacy</b>:</dt> 

<dd>Show legacy facts when querying all facts.</dd></dl>
<dl> 
<dt><b>-y</b>, <b>--yaml</b>:</dt> 

<dd>Output in YAML format.</dd></dl>
<dl> 
<dt><b>--strict</b>:</dt> 

<dd>Enable more aggressive error reporting.</dd></dl>
<dl> 
<dt><b>-t</b>, <b>--timing</b>:</dt> 

<dd>Show how much time it took to resolve each fact</dd></dl>
<dl> 
<dt><b>--sequential</b>:</dt> 

<dd>Resolve facts sequentially</dd></dl>
<dl> 
<dt><b>--http-debug</b>:</dt> 

<dd>Whether to write HTTP request and responses to stderr. This should never be used in production.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--puppet</b>:</dt> 

<dd>Load the Puppet libraries, thus allowing Facter to load Puppet-specific facts.</dd></dl>
<dl> 
<dt><b>--version, -v</b>:</dt> 

<dd>Print the version</dd></dl>
<dl> 
<dt><b>--list-block-groups</b>:</dt> 

<dd>List block groups</dd></dl>
<dl> 
<dt><b>--list-cache-groups</b>:</dt> 

<dd>List cache groups</dd></dl>
<dl> 
<dt><b>--help, -h</b>:</dt> 

<dd>Help for all arguments</dd></dl> <h2>FILES</h2>
<p><i>/etc/facter/facter.conf</i></p>
<p>A HOCON config file that can be used to specify directories for custom and external facts, set various command line options, and specify facts to block. See example below for details, or visit the GitHub README <i>https://github.com/puppetlabs/puppetlabs-hocon#overview</i>.</p> <h2>EXAMPLES</h2>
<p>Display all facts:</p>
<dl> 
 
<dd> <pre>$ facter
disks =&gt; {
  sda =&gt; {
    model =&gt; &quot;Virtual disk&quot;,
    size =&gt; &quot;8.00 GiB&quot;,
    size_bytes =&gt; 8589934592,
    vendor =&gt; &quot;ExampleVendor&quot;
  }
}
dmi =&gt; {
  bios =&gt; {
    release_date =&gt; &quot;06/23/2013&quot;,
    vendor =&gt; &quot;Example Vendor&quot;,
    version =&gt; &quot;6.00&quot;
  }
}
[...]</pre> </dd> 
 

</dl>
<p>Display a single structured fact:</p>
<dl> 
 
<dd> <pre>$ facter processors
{
  count =&gt; 2,
  isa =&gt; &quot;x86_64&quot;,
  models =&gt; [
    &quot;Intel(R) Xeon(R) CPU E5-2680 v2 @ 2.80GHz&quot;,
    &quot;Intel(R) Xeon(R) CPU E5-2680 v2 @ 2.80GHz&quot;
  ],
  physicalcount =&gt; 2
}</pre> </dd> 
 

</dl>
<p>Display a single fact nested within a structured fact:</p>
<dl> 
 
<dd> <pre>$ facter processors.isa
x86_64</pre> </dd> 
 

</dl>
<p>Display a single legacy fact. Note that non-structured facts existing in previous versions of Facter are still available, but are not displayed by default due to redundancy with newer structured facts:</p>
<dl> 
 
<dd> <pre>$ facter processorcount
2</pre> </dd> 
 

</dl>
<p>Format facts as JSON:</p>
<dl> 
 
<dd> <pre>$ facter --json os.name os.release.major processors.isa
{
  &quot;os.name&quot;: &quot;Ubuntu&quot;,
  &quot;os.release.major&quot;: &quot;14.04&quot;,
  &quot;processors.isa&quot;: &quot;x86_64&quot;
}</pre> </dd> 
 

</dl>
<p>An example config file.</p>
<dl> 
 
<dd> <pre># always loaded (CLI and as Ruby module)
global : {
    external-dir : &quot;~/external/facts&quot;,
    custom-dir   :  [
       &quot;~/custom/facts&quot;,
       &quot;~/custom/facts/more-facts&quot;
    ],
    no-external-facts : false,
    no-custom-facts   : false,
    no-ruby           : false
}
# loaded when running from the command line
cli : {
    debug     : false,
    trace     : true,
    verbose   : false,
    log-level : &quot;info&quot;
}
# always loaded, fact-specific configuration
facts : {
    # for valid blocklist entries, use --list-block-groups
    blocklist : [ &quot;file system&quot;, &quot;EC2&quot; ],
    # for valid time-to-live entries, use --list-cache-groups
    ttls : [ { &quot;timezone&quot; : 30 days } ]
}</pre> </dd> 
 

</dl>
