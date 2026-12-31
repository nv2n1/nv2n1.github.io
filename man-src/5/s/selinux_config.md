---
title: "selinux_config(5)"
name: "selinux_config"
section: "5"
letter: "s"
url: "/docs/linux/man/5-selinux_config/"
description: "config – The SELinux sub-system configuration file."
---

<p>config – The SELinux sub-system configuration file.</p>
 <h2>DESCRIPTION</h2>
<p>The SELinux <i>config</i> file controls the state of SELinux regarding:</p> <dl> 
<dt>1.</dt> 
<dd>The policy enforcement status - <i>enforcing</i>, <i>permissive</i> or <i>disabled</i>.</dd> 
<dt>2.</dt> 
<dd>The policy name or type that forms a path to the policy to be loaded and its supporting configuration files.</dd> 
<dt>3.</dt> 
<dd>How SELinux-aware login applications should behave if no valid SELinux users are configured.</dd> 
<dt>4.</dt> 
<dd>Whether the system is to be relabeled or not.</dd>
</dl> <p>The entries controlling these functions are described in the <b>FILE FORMAT</b> section.</p>
<p>The fully qualified path name of the SELinux configuration file is <i>/etc/selinux/config</i>.</p>
<p>If the <i>config</i> file is missing or corrupt, then no SELinux policy is loaded (i.e. SELinux is disabled).</p>
<p>The <b>sestatus</b> (8) command and the libselinux function <b>selinux_path</b> (3) will return the location of the <i>config</i> file.</p>
 <h2>FILE FORMAT</h2>
<p>The <i>config</i> file supports the following parameters:</p>

<p><b>SELINUX = </b><i>enforcing</i> | <i>permissive</i> | <i>disabled</i>
<br/>
<b>SELINUXTYPE = </b><i>policy_name</i>
<br/>
<b>REQUIRESEUSERS = </b><i>0</i> | <i>1</i>
<br/>
<b>AUTORELABEL = </b><i>0</i> | <i>1</i></p>
<p>Where: <br/> <b>SELINUX</b></p>
<p>This entry can contain one of three values:</p>
<dl> 
<dt><i>enforcing</i></dt> 
<dd>SELinux security policy is enforced.</dd> 
<dt><i>permissive</i></dt> 
<dd>SELinux security policy is not enforced but logs the warnings (i.e. the action is allowed to proceed).</dd> 
<dt><i>disabled</i></dt> 
<dd>No SELinux policy is loaded. This option was used to disable SELinux completely, which is now deprecated. Use the <b>selinux=0</b> kernel boot option instead (see <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)).</dd>
</dl> <p>The entry can be determined using the <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8) command or <b><a href="/docs/linux/man/3-selinux_getenforcemode/">selinux_getenforcemode</a></b>(3).</p> <p><b>SELINUXTYPE</b></p>
<p>The <i>policy_name</i> entry is used to identify the policy type, and becomes the directory name of where the policy and its configuration files are located.</p><p>The entry can be determined using the <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8) command or <b><a href="/docs/linux/man/3-selinux_getpolicytype/">selinux_getpolicytype</a></b>(3).</p>
<p>The <i>policy_name</i> is relative to a path that is defined within the SELinux subsystem that can be retrieved by using <b><a href="/docs/linux/man/3-selinux_path/">selinux_path</a></b>(3). An example entry retrieved by <b><a href="/docs/linux/man/3-selinux_path/">selinux_path</a></b>(3) is: <br/>
</p>
<p><i>/etc/selinux/</i></p>
<p>The <i>policy_name</i> is then appended to this and becomes the 'policy root' location that can be retrieved by <b>selinux_policy_root_path</b>(3). An example entry retrieved is:</p>
<p><i>/etc/selinux/targeted</i></p>
<p>The actual binary policy is located relative to this directory and also has a policy name pre-allocated. This information can be retrieved using <b><a href="/docs/linux/man/3-selinux_binary_policy_path/">selinux_binary_policy_path</a></b>(3). An example entry retrieved by <b><a href="/docs/linux/man/3-selinux_binary_policy_path/">selinux_binary_policy_path</a></b>(3) is: <br/>
</p>
<p><i>/etc/selinux/targeted/policy/policy</i></p>
<p>The binary policy name has by convention the SELinux policy version that it supports appended to it. The maximum policy version supported by the kernel can be determined using the <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8) command or <b><a href="/docs/linux/man/3-security_policyvers/">security_policyvers</a></b>(3). An example binary policy file with the version is: <br/>
</p>
<p><i>/etc/selinux/targeted/policy/policy.24</i></p> <p><b>REQUIRESEUSERS</b></p>
<p>This optional entry can be used to fail a login if there is no matching or default entry in the <b><a href="/docs/linux/man/5-seusers/">seusers</a></b>(5) file or if the <b>seusers</b> file is missing.</p><p>It is checked by <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) that is called by SELinux-aware login applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8).</p>
<p>If set to <i>0</i> or the entry missing:</p>
<p><b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) will return the GNU / Linux user name as the SELinux user.</p>
<p>If set to <i>1</i>:</p>
<p><b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) will fail.</p>
<p>The <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) man page should be consulted for its use. The format of the <i>seusers</i> file is shown in <b><a href="/docs/linux/man/5-seusers/">seusers</a></b>(5).</p>
 <p><b>AUTORELABEL</b></p>
<p>This is an optional entry that allows the file system to be relabeled.</p><p>If set to <i>0</i> and there is a file called <i>.autorelabel</i> in the root directory, then on a reboot, the loader will drop to a shell where a root login is required. An administrator can then manually relabel the file system.</p>
<p>If set to <i>1</i> or no entry present (the default) and there is a <i>.autorelabel</i> file in the root directory, then the file system will be automatically relabeled using <b>fixfiles -F restore</b></p>
<p>In both cases the <i>/.autorelabel</i> file will be removed so that relabeling is not done again.</p> 
 <h2>EXAMPLE</h2>
<p>This example <i>config</i> file shows the minimum contents for a system to run SELinux in enforcing mode, with a <i>policy_name</i> of 'targeted':</p>

<p>SELINUX = enforcing
<br/>
SELINUXTYPE = targeted</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8), <b><a href="/docs/linux/man/3-selinux_path/">selinux_path</a></b>(3), <b>selinux_policy_root_path</b>(3), <b><a href="/docs/linux/man/3-selinux_binary_policy_path/">selinux_binary_policy_path</a></b>(3), <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/8-fixfiles/">fixfiles</a></b>(8), <b><a href="/docs/linux/man/3-selinux_mkload_policy/">selinux_mkload_policy</a></b>(3), <b><a href="/docs/linux/man/3-selinux_getpolicytype/">selinux_getpolicytype</a></b>(3), <b><a href="/docs/linux/man/3-security_policyvers/">security_policyvers</a></b>(3), <b><a href="/docs/linux/man/3-selinux_getenforcemode/">selinux_getenforcemode</a></b>(3), <b><a href="/docs/linux/man/5-seusers/">seusers</a></b>(5) </p>
