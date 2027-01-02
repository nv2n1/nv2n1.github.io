---
title: "ganesha-config(8)"
name: "ganesha-config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-config/"
description: "ganesha-config – NFS Ganesha Configuration File"
---

<p>ganesha-config – NFS Ganesha Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ganesha/ganesha.conf</code></pre><h2>DESCRIPTION</h2>
<p>NFS-Ganesha obtains configuration data from the configuration file:</p> <p>/etc/ganesha/ganesha.conf</p><p>The configuration file consists of following parts:</p> <h3>Comments</h3>
<p>Empty lines and lines starting with '#' are comments.:</p> 
<pre># This whole line is a comment
Protocol = TCP; # The rest of this line is a comment
</pre>
<h3>Blocks</h3>
<p>Related options are grouped together into &quot;blocks&quot;. A block is a name followed by parameters enclosed between &quot;{&quot; and &quot;}&quot;. A block can contain other sub blocks as well.:</p> 
<pre>EXPORT
{
    Export_ID = 1;
    FSAL {
        Name = VFS:
    }
}
</pre>
<p>NOTE: FSAL is a sub block. Refer to <b>BLOCKS</b> section for list of blocks and options.</p> <h3>Options</h3>
<p>Configuration options can be of following types.</p>
<p>1. <b>Numeric.</b> Numeric options can be defined in octal, decimal, or hexadecimal. The format follows ANSI C syntax. eg.:</p> 
<pre>mode = 0755;  # This is octal 0755, 493 (decimal)
</pre>
<p>Numeric values can also be negated or logical NOT'd. eg.:</p> 
<pre>anonymousuid = -2; # this is a negative
mask = ~0xff; # Equivalent to 0xffffff00 (for 32 bit integers)
</pre>
<p>2. <b>Boolean.</b> Possible values are true, false, yes and no. 1 and 0 are not acceptable.</p>
<p>3. <b>List.</b> The option can contain a list of possible applicable values. Protocols = 3, 4, 9p;</p>
<p>4. <b>String.</b> String options such as export Path need not be enclosed in quotes but is recommended. If special characters are included, particularly non-ASCII characters, use of either single or double quotes may be required. Another set of strings that should be quoted are any strings that are a keyword or if spaces are part of the string.</p> <h3>Including other config files</h3>
<p>Additional files can be referenced in a configuration using '%include' or '%dir' or '%url' directives.:</p> 
<pre>%include &lt;filename&gt;
%dir &lt;directory_name&gt;
%url &lt;url, e.g., rados://mypool/mynamespace/myobject&gt;
</pre>
<p>The included file is inserted into the configuration text in place of the %include or %dir or %url line. Sub-inclusions may be to any depth. Filenames or directory or URLs may optionally use '&quot;':</p> 
<pre>%include base.conf
%include &quot;base.conf&quot;
%dir /etc/ganesha/ganesha_config/
%dir &quot;/etc/ganesha/ganesha_config/&quot;
%url rados://mypool/mynamespace/myobject
%url &quot;rados://mypool/mynamespace/myobject&quot;
%url rados://mypool/myobject
%url &quot;rados://mypool/myobject&quot;
</pre>
<p>In the case of rados:// URLs, providing a two-component URL indicates that the default namespace should be used.</p> <h3>Reloading Config</h3>
<p>A config reload can be triggered by sending the ganesha.nfsd process a SIGHUP. Not all config options may be changed with reload, those that can will be documented in the individual sections.</p>
<p>In general, currently dynamic config is supported for EXPORT and LOG options.</p> <h2>BLOCKS</h2>
<p>NFS-Ganesha supports the following blocks:</p> <h3>EXPORT {}</h3>
<p>Along with its configuration options, the <b>EXPORT</b> block supports <b>FSAL</b> and <b>CLIENT</b> sub-blocks. See ganesha-export-config(8) for usage of this block and its sub-blocks.</p> <h3>EXPORT_DEFAULTS {}</h3>
<p>Refer to ganesha-export-config(8) for usage</p> <h3>MDCACHE {}</h3>
<p>Refer to ganesha-cache-config(8) for usage</p> <h3>NFS_CORE_PARAM {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>NFS_IP_NAME {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>NFS_KRB5 {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>NFSv4 {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>_9P {}</h3>
<p>Refer to ganesha-9p-config(8) for usage</p> <h3>LOG {}</h3>
<p>Refer to ganesha-log-config(8) for usage</p>
<p>1.**LOG { FACILITY {} }** 2.**LOG { FORMAT {} }**</p> <h3>RADOS_KV {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>RADOS_URLS {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>FSAL_LIST {}</h3>
<p>Refer to ganesha-core-config(8) for usage</p> <h3>CEPH {}</h3>
<p>Refer to ganesha-ceph-config(8) for usage</p> <h3>GLUSTER {}</h3>
<p>Refer to ganesha-gluster-config(8) for usage</p> <h3>GPFS {}</h3>
<p>Refer to ganesha-gpfs-config(8) for usage</p> <h3>PROXY_V4 {}</h3>
<p>Refer to ganesha-proxy-config(8) for usage</p> <h3>PROXY_V3 {}</h3>
<p>Refer to ganesha-proxy-v3-config(8) for usage</p> <h3>RGW {}</h3>
<p>Refer to ganesha-rgw-config(8) for usage</p> <h3>VFS {}</h3>
<p>Refer to ganesha-vfs-config(8) for usage</p> <h3>XFS {}</h3>
<p>Refer to ganesha-xfs-config(8) for usage</p> <h3>QOS_DEFAULT_CONFIG {}</h3>
<p>Refer to ganesha-qos-config(8) for usage</p> <h2>EXAMPLE</h2>
<p>Along with &quot;ganesha.conf&quot;, for each installed FSAL, a sample config file is added at:</p>
<pre>/etc/ganesha</pre>
 <h2>SEE ALSO</h2>
<p>ganesha-log-config(8) ganesha-rgw-config(8) ganesha-vfs-config(8) ganesha-lustre-config(8) ganesha-xfs-config(8) ganesha-gpfs-config(8) ganesha-gluster-config(8) ganesha-9p-config(8) ganesha-proxy-config(8) ganesha-proxy-v3-config(8) ganesha-ceph-config(8) ganesha-core-config(8) ganesha-export-config(8) ganesha-qos-config(8)</p>
