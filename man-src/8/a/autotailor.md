---
title: "autotailor(8)"
name: "autotailor"
section: "8"
letter: "a"
url: "/docs/linux/man/8-autotailor/"
description: "autotailor – CLI tool for tailoring of SCAP data streams."
---

<p>autotailor – CLI tool for tailoring of SCAP data streams.</p> <h2>DESCRIPTION</h2>
<p>The autotailor tool produces tailoring files that SCAP-compliant scanners can use to complement SCAP data streams. A tailoring file adds a new profile, which is supposed to extend a profile that is already present in the data stream.</p>
<p>Tailoring can add, remove or refine rules, and it also can redefine contents of XCCDF variables.</p>
<p>The tool requires data stream location and ID of the base profile as inputs. Note however, that the referenced data stream is not opened, and the validity of tailoring is not checked against it. The tool doesn't prevent you from extending non-existent profiles, selecting non-existent rules, and so on.</p>
 <h2>SYNOPSIS</h2>
<pre><code>autotailor [OPTION...] DATASTREAM_FILE [BASE_PROFILE_ID]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--title TITLE</b></dt> 

</dl>
<p>Title of the new profile.</p>
<dl> 
<dt><b>--id-namespace ID_NAMESPACE</b></dt> 

</dl>
<p>The reverse-DNS style string that is part of entities IDs in the corresponding data stream. If left out, the default value 'org.ssgproject.content' is used.</p>
<dl> 
<dt><b>-v VAR=VALUE, --var-value VAR=VALUE</b></dt> 

</dl>
<p>Specify modification of the XCCDF value in form &lt;varname&gt;=&lt;value&gt;. Name of the variable can be either its full name, or the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_value' prefix will be prepended internally. Specify the argument multiple times if needed.</p>
<dl> 
<dt><b>-v VAR=SELECTOR, --var-value VAR=SELECTOR</b></dt> 

</dl>
<p>Specify refinement of the XCCDF value in form &lt;varname&gt;=&lt;selector&gt;. Name of the variable can be either its full name, or the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_value' prefix will be prepended internally. Specify the argument multiple times if needed.</p>
<dl> 
<dt><b>-r RULE=ROLE, --rule-role RULE=ROLE</b></dt> 

</dl>
<p>Specify refinement of the XCCDF rule role in form &lt;rule_id&gt;=&lt;role&gt;. Name of the rule can be either its full name, or the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_rule_' prefix will be prepended internally. The value of &lt;role&gt; can be one of full, unscored, unchecked. Specify the argument multiple times if needed.</p>
<dl> 
<dt><b>-e RULE=SEVERITY, --rule-severity RULE=SEVERITY</b></dt> 

</dl>
<p>Specify refinement of the XCCDF rule severity in form &lt;rule_id&gt;=&lt;severity&gt;. Name of the rule can be either its full name, or the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_rule_' prefix will be prepended internally. The value of &lt;severity&gt; can be one of unknown, info, low, medium, high. Specify the argument multiple times if needed.</p>
<dl> 
<dt><b>-s RULE_ID, --select RULE_ID</b></dt> 

</dl>
<p>Specify the rule to select. The rule ID can be either full, or just the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_rule' prefix will be prepended internally. Specify the argument multiple times if needed.</p>
<dl> 
<dt><b>-u RULE_ID, --unselect RULE_ID</b></dt> 

</dl>
<p>Specify the rule to unselect. The argument works the same way as the --select argument.</p>
<dl> 
<dt><b>-p TAILORED_PROFILE_ID, --tailored-profile-id TAILORED_PROFILE_ID</b></dt> 

</dl>
<p>Specify the ID of the tailored profile. The ID of the new profile can be either its full ID, or the suffix, in which case the 'xccdf_&lt;id-namespace&gt;_profile_' prefix will be prepended internally. If left out, the new ID will be obtained by appending '_customized' to the tailored profile ID.</p>
<dl> 
<dt><b>--new-profile-id NEW_PROFILE_ID</b></dt> 

</dl>
<p>Synonym of --tailored-profile-id.</p>
<dl> 
<dt><b>--json-tailoring JSON_TAILORING_FILE</b></dt> 

</dl>
<p>Import tailoring from a JSON file (https://github.com/ComplianceAsCode/schemas/tree/main/tailoring). This option makes BASE_PROFILE_ID positional argument optional. However, data passed in the command line options takes precedence over JSON contents, including the BASE_PROFILE_ID argument. JSON tailoring can be accompanied with additional command-line options to either override contents of an existing profile (along with --tailored-profile-id identifier) or to create an extra profile (BASE_PROFILE_ID is a mandatory argument in this case and --tailored-profile-id is optional) in the resulting XCCDF tailoring file.</p>
 <h2>USAGE</h2> <h3>Modify a variable value</h3>
<p>$ autotailor --var-value xccdf_org.ssgproject.content_value_var_screensaver_lock_delay=120 -o tailoring.xml ssg-rhel8-ds.xml xccdf_org.ssgproject.content_profile_pci_dss</p>
<p>The utility allows you to specify the ID namespace using the --namespace-id option, so you don't have to repeat the xccdf_org.ssgproject.content_... prefix everywhere. The default namespace ID is actually org.ssgproject.content, so the following invocations are equivalent to the first one:</p>
<p>$ autotailor --var-value var_screensaver_lock_delay=120 --namespace-id org.ssgproject.content -o tailoring.xml ssg-rhel8-ds.xml pci_dss</p>
<p>$ autotailor --var-value var_screensaver_lock_delay=120 -o tailoring.xml ssg-rhel8-ds.xml pci_dss</p>
<p>The tailoring tailoring_file defines a new profile, xccdf_org.ssgproject.content_profile_pci_dss_customized, which alters the screensaver lock delay.</p>
 <h3>Perform more modifications</h3>
<p>$ autotailor --var-value var_screensaver_lock_delay=120 --select gconf_gnome_screensaver_idle_delay --var-value inactivity_timeout_value=600 ssg-rhel8-ds.xml pci_dss</p>
 <h3>Import JSON tailoring</h3>
<p>$ autotailor ssg-rhel8-ds.xml --json-tailoring tailoring.json</p>
 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Matěj Týč &lt;matyc@redhat.com&gt;
Jan Černý &lt;jcerny@redhat.com&gt;
Evgenii Kolesnikov &lt;ekolesni@redhat.com&gt;</pre>
