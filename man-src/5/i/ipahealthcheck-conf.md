---
title: "ipahealthcheck.conf(5)"
name: "ipahealthcheck-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipahealthcheck-conf/"
description: "ipahealthcheck.conf – ipa-healthcheck configuration file"
---

<p>ipahealthcheck.conf – ipa-healthcheck configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ipahealthcheck/ipahealthcheck.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ipahealthcheck.conf </i>configuration file is used to set the defaults when running ipa-healthcheck.</p>
 <h2>SYNTAX</h2>
<p>The configuration options are not case sensitive. The values may be case sensitive, depending on the option.</p>
<p>Blank lines are ignored. Lines beginning with # are comments and are ignored.</p>
<p>Valid lines consist of an option name, an equals sign and a value. Spaces surrounding equals sign are ignored. An option terminates at the end of a line.</p>
<p>Values should not be quoted, the quotes will not be stripped.</p>
<p> <br/> # Wrong - don't include quotes <br/> verbose = &quot;True&quot;</p>
<p> <br/> # Right - Properly formatted options <br/> verbose = True <br/> verbose=True</p>
<p>Options must appear in the section named [default]. There are no other sections defined or used currently.</p>
<p>Options may be defined that are not used. Be careful of misspellings, they will not be rejected.</p> <h2>EXCLUDES</h2>
<p>There may be reasons that a user will want to suppress some results. One example is a customer certificate that is generating a warning because it is unknown to IPA. Excluding a result key does not prevent it from running, it is filtered from the reported results. Excluding by source or check will prevent it from running at all. Services will not be excluded because other checks may rely on them (ipahealthcheck.meta.services).</p>
<p>Each excludes type may be listed multiple times. Invalid sources, checks and/or keys will not be flagged. These configuration options are only processed when found in the EXCLUDES section and are otherwise ignored.</p>
<p>Users are encouraged to annotate the reason for excluding the results so the reason is not lost.</p>
<p>Results can be suppressed or excluded in three ways:</p>
<dl> 
 
<dd>• source, e.g. ipahealthcheck.ipa.certs</dd> 
 
<dd>• check, e.g. IPADNSSystemRecordsCheck</dd> 
 
<dd>• report key, e.g. 20210910141457 (certmonger tracking id)</dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are relevant in each section.</p>
<dl> 
<dt>[default]</dt> 
 
<dt><b>cert_expiration_days</b></dt> 
<dd>The number of days left before a certificate expires to start displaying a warning. The default is 28.</dd> 
<dt><b>timeout</b></dt> 
<dd>The time allowed in seconds for each check to run before being considered an error. The default is 10.</dd> 
<dt>[excludes]</dt> 
 
<dt><b>source</b></dt> 
<dd>Filter results based on the check source.</dd> 
<dt><b>check</b></dt> 
<dd>Filter results based on the check name.</dd> 
<dt><b>key</b></dt> 
<dd>Filter results based on the result key in the healthcheck output.</dd> 
<dt>All command-line options may be included in the configuration file. Dashes must be converted to underscore for the configuration file, e.g. --output-type becomes output_type. All options, including those that don't make sense in a config file, like --list-sources, are allowed. Let the buyer beware.</dt> 
 
<dt>The purpose of allowing command-line options to be in the configuration file is for automation without having to tweak the automation script. For example, if you want the default output type to be human for the systemd timer automated runs, settting output_type=human in the configuration file will do this. When loading configuration the first option wins, so if any option is in the configuration file then it cannot be overridden by the command-line unless a different configuration file is specified (see --config).</dt> 
 
<dt>There may be conflicting exceptions. For example, if all=True is set in the configuration file, and the command-line contains --failures-only, then only failures will be displayed because of the way the option evaluation is done.</dt> 
 
<dt>Options that don't make sense for the configuration file include --list-sources and --input-file.</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ipahealthcheck/ipahealthcheck.conf</i></dt> 
<dd>configuration file  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>7 days left before a certificate expires to start displaying a warning:</dt> 

</dl>
<p><br/> [default]
<br/> cert_expiration_days=7</p>
<p>Exclude all certificate checks:</p>

<p><br/> [excludes]
<br/> source=ipahealthcheck.ipa.certs</p>
<p>Don't warn about a custom certificate being tracked by certmonger:</p>

<p><br/> [excludes]
<br/> key=20210910141452</p>
 <h2>SEE ALSO</h2>
<p><b>ipa-healthcheck</b>(8)</p>
