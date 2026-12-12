---
title: "cfengine(8)"
name: "cfengine"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cfengine/"
description: "cfengine – network configuration engine"
---

<p>cfengine &#8211; network configuration engine</p>
<h2>Synopsis</h2>
<p>/usr/local/sbin/cfagent [options] /usr/local/sbin/cfrun [options] /usr/local/sbin/cfservd /usr/local/sbin/cfexecd /usr/local/sbin/cfenvd /usr/local/sbin/cfkey /usr/local/sbin/cfenvgraph </p>
<h2>Description</h2>
<p><code>cfengine</code> is a language based system specifically designed for testing and configuring unix-like systems attached to a TCP/IP network. You can think of <code>cfengine</code> as a very high level language &#8212; much higher level than Perl or shell. A single statement can result in many hundreds of links being created, or the permissions of many hundreds of files being set. The idea of <code>cfenginge</code> is to create a single file or set of configuration files which will describe the setup of every host on your network. </p>
<p> <code>cfagent</code> runs on every host and parses one file (or file-set), the configuration of the host is checked against this file and, if desired, any deviations are fixed. <code>cfagent</code> reads a configuration file called cfengine.conf in a directory pointed to by the environment variable CFINPUTS. <code>cfagent</code> performs host integrity and security checks as well as installing and repairing system configuration.</p>
<h2>Command Line Options</h2>
<dl>
<dt>-a (--sysadm)</dt>
<dd>Print only the name of the system administrator then quit.</dd>
<dt>-b (--force-net-copy)</dt>
<dd>Forces net copy even if remote server is localhost</dd>
<dt>-c (--no-check-files)</dt>
<dd>Do not check access rights on file systems</dd>
<dt>-C (--no-check-mounts)</dt>
<dd>Check mount points for consistency. If this option is set then directories which lie in the &#8221;mount point&#8220; area are checked to see whether there is anything mounted on them.</dd>
<dt>-d (--debug)</dt>
<dd>Enable debugging output. (parsing -d1,run, -d2, lite -d3)</dd>
<dt>-D (--define)</dt>
<dd>Define a compound class symbol of the form alpha.beta.gamma.</dd>
<dt>-e (--no-edits)</dt>
<dd>Suppress file editing.</dd>
<dt>-E (--enforce-links)</dt>
<dd>Globally force links to be created where plain files or links already exist. You have to use this in interactive mode and answer a yes/no query before <code>cfagent</code> will run like this.</dd>
<dt>-f (--file)</dt>
<dd>Parse filename after this switch. By default <code>cfagent</code> looks for a file called cfengine.conf in the current directory.</dd>
<dt>-h (--help )</dt>
<dd>Help information. Display version banner and options summary.</dd>
<dt>-H (--no-hard-classes)</dt>
<dd>Prevents <code>cfagent</code> from generating any internal class name information. Can be used for emulation purposes.</dd>
<dt>-i (--no-ifconfig)</dt>
<dd>Do not attempt to configure the local area network interface.</dd>
<dt>-I (--inform)</dt>
<dd>Switches on the inform output level, whereby <code>cfagent</code> reports everything it changes..</dd>
<dt>-k (--no-copy)</dt>
<dd>Do not copy/image any files.</dd>
<dt>-K (--no-lock)</dt>
<dd>Ignore locks when running.</dd>
<dt>-l (--traverse-links)</dt>
<dd>Normally <code>cfagent</code> does not follow symbolic links when recursively parsing directories. This option will force it to do so.</dd>
<dt>-L (--delete-stale-links)</dt>
<dd>Delete links which do not point to existing files (except in user home directories, which are not touched).</dd>
<dt>-m (--no-mount)</dt>
<dd>Do not attempt to mount file systems or edit the filesystem table.</dd>
<dt>-M (--no-modules)</dt>
<dd>Ignore modules in actionsequence.</dd>
<dt>-n (--recon,&#8211;dry-run,&#8211;just-print)</dt>
<dd>No action. Only print what has to be done without actually doing it.</dd>
<dt>-N (--negate,&#8211;undefine)</dt>
<dd>Cancel a set of classes, or undefine (set value to false) a compound class of the form alpha.beta.gamma.</dd>
<dt>-p (--parse-only)</dt>
<dd>Parse file and then stop. Used for checking the syntax of a program.</dd>
<dt>-q (--no-splay)</dt>
<dd>Switch off host splaying (sleeping).</dd>
<dt>-s (--no-commands)</dt>
<dd>Do not execute scripts or shell commands.</dd>
<dt>-S (--silent)</dt>
<dd>Silence run time warnings.</dd>
<dt>-t (--no-tidy)</dt>
<dd>Do not tidy file systems.</dd>
<dt>-u (--use-env)</dt>
<dd>Causes <code>cfagent</code> to generate an environment variable CFALLCLASSES which can be read by child processes (scripts). This variable contains a summary of all the currently defined classes at any given time. This option causes some system 5 systems to generate a Bus Error or segmentation fault.</dd>
<dt>-U (--underscore-classes)</dt>
<dd>When this option is set, <code>cfagent</code> adds an underscore to the beginning of all hard system classes (like _sun4, _linux etc.) This can be used to avoid naming conflicts if you are so injudicious as to name a host by the name of a hard class. Other classes are not affected.</dd>
<dt>-v (--verbose)</dt>
<dd>Verbose mode. Prints detailed information about actions and state.</dd>
<dt>-V (--version)</dt>
<dd>Print only the version string and then quit.</dd>
<dt>-x (--no-preconf)</dt>
<dd>Do not execute the cf.preconf net configuration file.</dd>
<dt>-X (--no-links)</dt>
<dd>Do not execute the links section of a program.</dd>
<dt>-w (--no-warn,&#8211;quiet)</dt>
<dd>Do not print warning messages.</dd></dl>
<h2>Author</h2>
<p>Mark Burgess, Oslo University College</p>
<h2>Information</h2>
<p><a rel="nofollow" href="http://www.cfengine.org">http://www.cfengine.org</a></p>
