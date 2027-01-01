---
title: "get_htcondor(1)"
name: "get_htcondor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get_htcondor/"
description: "get_htcondor – HTCondor Manual"
---

<p>get_htcondor – HTCondor Manual</p>
<p>Install and configure HTCondor on Linux machines.</p>

 <h2>SYNOPSIS</h2>
<p>get_htcondor &lt;-h | --help&gt;</p><p>get_htcondor [--[no-]dry-run] [--channel name] [--minicondor | [--central-manager | --submit | --execute] central-manager-name] [--shared-filesystem-domain filesystem-domain-name]</p><p>get_htcondor --dist</p><h2>DESCRIPTION</h2>
<p>This tool installs and configure HTCondor on Linux machines. See &lt;https://htcondor.readthedocs.io/en/latest/getting-htcondor&gt; for detailed instructions. This page is intended as a quick reference to its options; it also includes a section about the reasons for the configurations it installs.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print a usage reminder.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not issue commands, only print them. [default]</dd> 
<dt><b>--no-dry-run</b></dt> 
<dd>Issue all the commands needed to install HTCondor.</dd> 
<dt><b>--channel</b> <i>name</i></dt> 
<dd>Specify channel <i>name</i> to install; <i>name</i> may be <b>current</b>, the most recent release with new features [default] or <b>stable</b>, the most recent release with only bug-fixes</dd> 
<dt><b>--dist</b></dt> 
<dd>Display the detected operating system and exit.</dd> 
<dt><b>--minicondor</b></dt> 
<dd>Configure as a single-machine (&quot;mini&quot;) HTCondor. [default]</dd>
</dl>
<p><b>--central-manager</b> <i>central-manager-name</i></p>
<p><b>--submit</b> <i>central-manager-name</i></p>
<p><b>--execute</b> <i>central-manager-name</i></p> <p>Configure this installation with the central manager, submit, or execute role.</p><p><b>--shared-filesystem-domain</b> <i>filesystem-domain-name</i></p> <p>Configure this installation to assume that machines specifying the same <i>filesystem-domain-name</i> share a filesystem.</p><h2>EXIT STATUS</h2>
<p>On success, exits with code 0. Failures detected by <b>get_htcondor</b> will result in exit code 1. Other failures may have other exit codes.</p> <h2>INSTALLED CONFIGURATION</h2>
<p>This tool may install four different configurations. We discuss the single-machine configuration first, and then the three parts of the multi-machine configuration as a group. Our goal is to document the reasoning behind the details, because the details can obscure that reasoning, and because the details will change as we continue to improve HTCondor.</p>
<p>As a general note, the configurations this tool installs make extensive use of metaknobs, lines in HTCondor configuration files that look like <b>use x : y</b>. To determine exactly what configuration a metaknob sets, run <b>condor_config_val use x:y</b>.</p> <h3>Single-Machine Installation</h3>
<p>The single-machine installation performed by <i>get_htcondor</i> uses the <b>minicondor</b> package. (A &quot;mini&quot; HTCondor is a single-machine HTCondor system installed with administrative privileges.) Because the different roles in the HTCondor system are all on the same machine, we configure all network communications to occur over the loopback device, where we don't have to worry about eavesdropping or requiring encryption. We use the <b>FS</b> method, which depends on the local filesytem, to identify which user is attempting to connect, and restrict access correspondingly.</p>
<p>The <i>get_htcondor</i> tool installs the standard minicondor package from the HTCondor repositories; see the file it creates, <b>/etc/condor/config.d/00-minicondor</b>, for details.</p> <h3>Multi-Machine Installation</h3>
<p>Because the three roles must communicate over the network to form a complete pool in this case,, security is a much bigger concern; we therefore require authentication and encryption on every connection. Thankfully, almost all of the network communication is daemon-to-daemon, so we don't have to burden individual users with that aspect of security. Instead, users submit jobs on the submit-role machine, using <b>FS</b> to authenticate. Users may also need to contact the central manager (when running <b>condor_status</b>, for example), but they never need to write anything to it, so we've configured authentication for read-only commands to be optional.</p>
<p>Daemon-to-daemon communication is authenticated with the IDTOKENS method. (If a user needs to submit jobs remotely, they can also use the IDTOKENS method, it's just more work; see <b>condor_token_fetch</b>.) Each role installed by this tool has a copy of the password, which is used to generate an IDTOKEN, which is used for all daemon-to-daemon authentication; both the password and the IDTOKEN can only be read by privileged processes. An IDTOKEN can only be validated by the holder of the corresponding password, so each daemon in the pool has to have both.</p>
<p>This tool installs the role-specific configuration in the files <b>/etc/condor/config.d/01-central-manager.config</b>, <b>/etc/condor/config.d/01-submit.config</b>, and <b>/etc/condor/config.d/01-execute.config</b>; consult them for details.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
