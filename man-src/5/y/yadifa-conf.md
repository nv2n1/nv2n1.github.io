---
title: "yadifa.conf(5)"
name: "yadifa-conf"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yadifa-conf/"
description: "yadifa.conf – configuration file for yadifa(8)."
---

<p>yadifa.conf – configuration file for <i><a href="/docs/linux/man/8-yadifa/">yadifa</a></i>(8).</p> <h2>SYNOPSIS</h2>
<pre><code>${SYSCONFDIR}/yadifa.conf</code></pre><h2>DESCRIPTION</h2>
<p>The configuration of yadifa has several containers:</p>
<dl> 
<dt><b>&lt;yadifa-ctrl&gt;</b></dt> 
<dd>Controller module settings</dd> 
<dt><b>&lt;key&gt;</b></dt> 
<dd>TSIG keys</dd>
</dl>
<p>The configuration supports included files. <br/> example: include /home/yadifa/yadifa-keys.conf</p>
<p>The configuration files can be nested.</p>
<p>The configuration consists of:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Container, which starts with <b>&lt;container name&gt;</b> and ends with <b>&lt;/container name&gt;</b></dd> 
<dt><b>*</b></dt> 
<dd>Variable name</dd> 
<dt><b>*</b></dt> 
<dd>1 or 2 arguments</dd> 
<dt><b>*</b></dt> 
<dd>Arguments can contain 1 or more comma separated values.</dd>
</dl>
<p>eg.</p>

<pre>&lt;container&gt;
    # variable  argument
    variable    value1  
    # variable  argument1       argument2
    variable    value1          value2
    # variable  argument1
    variable    value1,value2
&lt;/container&gt;
</pre> <h2>EXAMPLES</h2>
<p>Examples of containers defined for a configuration file.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Controller</dd>
</dl>

<pre>&lt;yadifa-ctrl&gt;
    server        &quot;192.0.2.1 port 53&quot;
    tsig-key-name controller
&lt;/yadifa-ctrl&gt;
</pre>
<dl> 
<dt><b>*</b></dt> 
<dd>KEY, controller TSIG key definition (the name is arbitrary)</dd>
</dl>

<pre>&lt;key&gt;
    name        controller
    algorithm   hmac-md5
    secret      WorthlessKeyForExample==
&lt;/key&gt;
</pre> <h2>FILES</h2>
<dl> 
<dt>yadifa</dt> 
<dd>The name server remote client.</dd> 
<dt>${SYSCONFDIR}/yadifa.conf</dt> 
<dd>default conffile.</dd> 
<dt>${HOME}/.yadifa.rc</dt> 
<dd>default rcfile.</dd> 
<dt>yadifa.conf.5</dt> 
<dd>This man page.</dd> 
<dt>yadifa.8</dt> 
<dd>Man page for yadifa.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-yadifa-rc/">yadifa.rc</a></i>(5) <i><a href="/docs/linux/man/8-yadifa/">yadifa</a></i>(8)</p> <h2>NOTES</h2>
<p>Since unquoted leading whitespace is generally ignored in the yadifa.conf you can indent everything to taste.</p> <h2>CHANGES</h2>
<p>Please check the file README from the sources.</p> <h2>VERSION</h2>
<p>Version: 3.0.9 of 2026-03-24</p> <h2>MAILING LISTS</h2>
<p>There exists a mailinglist for questions relating to any program in the yadifa package: <br/>
</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>yadifa-users@mailinglists.yadifa.eu</b> <br/> for submitting questions/answers.</dd> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-users</b> <br/> for subscription requests.</dd>
</dl>
<p>If you would like to stay informed about new versions and official patches send a subscription request to via:</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-announcements</b></dd>
</dl>
<p>(this is a readonly list).</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)2011-2025, EURid <br/> B-1831 Diegem, Belgium <br/> <b>info@yadifa.eu</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Gery Van Emelen <br/> Email: <b>Gery.VanEmelen@EURid.eu</b> <br/> Eric Diaz Fernandez <br/> Email: <b>Eric.DiazFernandez@EURid.eu</b></p>
<p>WWW: <b>http://www.EURid.eu</b></p>
