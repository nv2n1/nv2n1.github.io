---
title: "fai(8)"
name: "fai"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai/"
description: "fai – Fully Automatic Installation"
---

<p>fai – Fully Automatic Installation</p> <h2>SYNOPSIS</h2>
<pre><code>fai [options] ACTION
fai [options] dirinstall DIRECTORY
fai [options] install DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>FAI allows for non-interactive initial installation and online maintenance (&quot;softupdates&quot;) of operating systems according to a user-defined configuration.</p>
<p>fai starts an fai-action, e.g. an installation or a softupdate. If the variable FAI_ACTION is defined, this action will be performed. The command line argument will override the value of FAI_ACTION. You can also define your own actions which will be executed when specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt>ACTION is required.</dt> 
 
<dt><b>-C CFDIR</b></dt> 
<dd>Use CFDIR as the configuration directory. Default is /etc/fai.</dd> 
<dt><b>-c|--class </b><i>class[,class]</i></dt> 
<dd>Define classes. Multiple classes must be comma separated. If not specified, use the shell environment variable $classes (space separated). The first class has lowest priority. You need the script class/01-classes in your config space for this to work, since -c only sets the variable $cmdlineclasses.</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-N|--new</b></dt> 
<dd>Renew the list of defined classes. By default, FAI uses the list of classes which was created during the first installation and skips calling fai-class(1). You need this option for the first softupdate if the system was not installed with FAI, you can also use it in subsequent runs.</dd> 
<dt><b>-s|--cspace &lt;URL&gt;</b></dt> 
<dd>URL of the config space. See fai.conf for more information on the format and which types of protocol are supported. This overrides the setting of FAI_CONFIG_SRC in /etc/fai.</dd> 
<dt><b>-u|--hostname &lt;HOSTNAME&gt;</b></dt> 
<dd>Use this hostname instead the output of the hostname command. This is useful in conjunction with the dirinstall action, where you want to manually define a hostname that should be used for defining classes and for the network setup and other stuff. There, you don't want the name of the host where you run fai dirinstall to be used - because programs in a chroot, or in a virtualized OS instance should run with their own name, and install their own set of classes.</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>Create verbose output.</dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>install</b></dt> 
<dd>starts a fully automatic installation:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>setup the fai environment (create ramdisk, get configuration data,...)</dd> 
<dt>2.</dt> 
<dd>define classes and variables</dd> 
<dt>3.</dt> 
<dd>partition the local hard disk and create file systems</dd> 
<dt>4.</dt> 
<dd>install new software packages</dd> 
<dt>5.</dt> 
<dd>call configuration scripts</dd> 
<dt>6.</dt> 
<dd>check and save the logfiles</dd>
</dl> 
<dl> 
<dt><b>sysinfo</b></dt> 
<dd>starts a system rescue:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>setup the fai environment (create ramdisk, get configuration data,...)</dd> 
<dt>2.</dt> 
<dd>define classes and variables</dd> 
<dt>3.</dt> 
<dd>do different types of hardware detection and print hardware info</dd> 
<dt>4.</dt> 
<dd>save the logfiles</dd>
</dl> 
<dl> 
<dt><b>softupdate</b></dt> 
<dd>starts a softupdate:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>fetch FAI configuration according to /etc/fai/fai.conf</dd> 
<dt>2.</dt> 
<dd>define classes and variables</dd> 
<dt>3.</dt> 
<dd>update the installed packages</dd> 
<dt>4.</dt> 
<dd>install new software</dd> 
<dt>5.</dt> 
<dd>call configuration scripts</dd> 
<dt>6.</dt> 
<dd>check and save the logfiles</dd>
</dl> 
<dl> 
<dt><b>inventory</b></dt> 
<dd>print hardware inventory:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>setup the fai environment</dd> 
<dt>2.</dt> 
<dd>define classes and variables</dd> 
<dt>3.</dt> 
<dd>List information about CPU, RAM, network devices, hard disks</dd> 
<dt>4.</dt> 
<dd>save the logfiles</dd>
</dl> 
<dl> 
<dt><b>dirinstall [DIR]</b></dt> 
<dd>Installation into a directory. This is nearly the same action as install except for skipping the task that partitions the hard disks and creates the file systems. Classes can be defined with option -c, or by giving the hostname with -u or --hostname and enabling automatic definition by class scripts from hostname with -N. (Without -N class scripts aren't executed)  </dd>
</dl> <h2>NOTES</h2>
<p>Running with action &quot;install&quot; on a running system will almost certainly destroy it.</p> <h2>EXAMPLES</h2><p> fai -v -s file:///srv/fai/config -cDEFAULT,FAIBASE dirinstall /srv/etchroot</p>
<p>This command will do an installation into the directory /src/etchroot. For defining variables, selecting the software packages and calling the customization script the classes DEFAULT, FAIBASE and LAST are used.</p>
 <h2>SEE ALSO</h2>
<p>This program is the central part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use FAI. The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Henning Glawe &lt;glaweh@physik.fu-berlin.de&gt; and Thomas Lange &lt;lange@cs.uni-koeln.de&gt;.</p>
