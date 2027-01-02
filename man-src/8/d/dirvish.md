---
title: "dirvish(8)"
name: "dirvish"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dirvish/"
description: "dirvish – Disk based virtual image network backup system"
---

<p>dirvish – Disk based virtual image network backup system</p> <h2>SYNOPSIS</h2>
<pre><code>dirvish --vault vault [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>Create a backup image of a client directory tree.</p>
<p>Each image is a directory containing transfer <b>log,</b> <b>summary,</b> <b>tree</b> and if transfer errors were detected an <b>rsync_error</b> file. The transfer <b>log</b> retains the the output of any pre and post processing commands and the rsync log listing all files that were changed or added with some statistical information. The <b>summary</b> file contains all the information about how the image was created and meta-data for managing the image in config file format. Tree is the copy of the client tree.</p>
<p>The client directory tree is compared with an existing image to create a new image. Unchanged files are shared between images. For changed files only those parts that actually change are transfered over the network. Unchanged portions of files are copied from the reference image.</p>
<p>The resulting images contain complete copies of the original trees preserving ownership and file permissions. In this way even though the backups are made incrementally, each image can be used independently for restores or to make removable-media off-site copies or archives.</p>
<p>The removal of an image will have no effect on other images.</p> <h2>OPTIONS</h2>
<p>Each option on the command line may be specified any number of times. Those options that support lists in the config files will accumulate all of their arguments otherwise each specification will override the ones before.</p>
<p>As configuration files are loaded they may override options on the command line.</p>
<p>Each option may be unambiguously abbreviated.</p>
<dl> 
<dt><b>--branch</b><i> [vault:]branch_name</i></dt> 
<dd>Specify a branch to use. <p>A branch is a sequence of images.</p> <p>If a vault has been specified either here or with <b>--vault</b> the first time this option is used it will attempt to load the config file <i>branch_name</i> or <i>branch_name</i><b>.conf</b> from the vault.</p> </dd> 
<dt><b>--config</b><i> config-file</i></dt> 
<dd>Load options from the specified file. <p>If this precedes <b>--vault</b> the <b>--vault</b> option will not load it's own config file.</p> <p>If vault has been set and <i>config-file</i> is a bare filename the presence of one in the vault will take precedence over one in the current directory. To specify one in the current directory after <b>--vault</b> use <b>./</b> to precede the name.</p> <p>The master configuration file will be read prior to processing options.</p> </dd> 
<dt><b>--expire</b><i> expire_date</i></dt> 
<dd>Specify a time for the image to expire. <p>See <b>Time::ParseDate(3pm)</b> for details.</p> <p>This does not actually expire anything. What it does do is add an <b>Expire:</b> field to the image summary file containing an absolute time so that a <b>dirvish-expire</b> or another tool outside of dirvish can decide when to remove old images.</p> </dd> 
<dt><b>--image</b><i> image_name</i></dt> 
<dd>Specify a name for the image. <p><i>image_name</i> is passed through <b>POSIX::strftime</b></p> <p>See <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> for details.</p> </dd> 
<dt><b>--image-time</b><i> parsedate_expression</i></dt> 
<dd>Time to use when creating the image name. <p>If an absolute time without a date is provided it will be forced into the past. If this isn't set the current time will be used.</p> <p>See <b>Time::ParseDate(3pm)</b> for details.</p> </dd> 
<dt><b>--init</b></dt> 
<dd>Create an initial image. <p>Create the image entirely from the source tree without the use of a reference image.</p> </dd> 
<dt><b>--no-run</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Don't actually do anything. <p>Process all configuration files, options and tests then produce a summary/configuration file on standard output and exit.</p> </dd> 
<dt><b>--reference</b><i> branch_name|image_name</i></dt> 
<dd>Specify an existing image or a branch from which to create the new image. <p>If a branch_name is specified, the last existing image from its history file will be used. A branch will take precedence over an image of the same name.</p> </dd> 
<dt><b>--reset</b><i> option</i></dt> 
<dd>Reset the values in an accumulating <i>option</i>.</dd> 
<dt><b>--summary short|long</b></dt> 
<dd>Specify summary format. <p>A short summary will only include final used values. A long summary will include all configuration values.</p> <p>Default value: <b>short</b></p> </dd> 
<dt><b>--vault</b><i> vault[:branch_name]</i></dt> 
<dd>Specify the vault to store the image in. <p>If not preceeded by <b>--config</b> this will attempt to load the config file <b>default</b> or <b>default.conf</b> within the <i>vault</i>.</p> <p>If <i>branch_name</i> is specified here this will behave exactly like the <b>--branch</b> option and <i>branch_name</i> or <i>branch_name</i>.conf will be attempted instead of <b>default.conf</b>.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Print version string and exit.</dd>
</dl> <h2>EXIT CODES</h2>
<p>To facilitate further automation and integration of <b>dirvish</b> with other tools <b>dirvish</b> provides rationalised exit codes. The exit codes are range based. While the code for a specific error may change from one version to another it will remain within the specified range. So don't test for specific exit codes but instead test for a range of values. To the degree possible higher value ranges indicate more severe errors.</p>
<dl> 
<dt>0</dt> 
<dd>success</dd> 
<dt>1-19</dt> 
<dd>The backup job reported warnings.</dd> 
<dt>20-39</dt> 
<dd>An error occurred during index generation and cleanup.</dd> 
<dt>40-49</dt> 
<dd>A post-client or post-server command could not be run.</dd> 
<dt>50-59</dt> 
<dd>The post-client command reported an error. Its exit code modulo 10 is added to 50</dd> 
<dt>60-69</dt> 
<dd>The post-server command reported an error. Its exit code modulo 10 is added to 60</dd> 
<dt>70-79</dt> 
<dd>A post-client or post-server command could not be run.</dd> 
<dt>80-89</dt> 
<dd>The pre-server command reported an error. Its exit code modulo 10 is added to 80</dd> 
<dt>90-99</dt> 
<dd>The pre-server command reported an error. Its exit code modulo 10 is added to 90</dd> 
<dt>100-149</dt> 
<dd>Rsync encountered a non-fatal error.</dd> 
<dt>150-199</dt> 
<dd>Rsync encountered a fatal error.</dd> 
<dt>200-219</dt> 
<dd>An error was encountered in loading a configuration file.</dd> 
<dt>220-254</dt> 
<dd>An error was detected in the configuration.</dd> 
<dt>255</dt> 
<dd>Incorrect usage.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dirvish/master.conf</b></dt> 
<dd>alternate master configuration file.</dd> 
<dt><b>/etc/dirvish.conf</b></dt> 
<dd>master configuration file.</dd> 
<dt><b>/etc/dirvish/<i>client</i>[.conf]</b></dt> 
<dd>client configuration file.</dd> 
<dt><i>bank/vault/</i><b>dirvish/default[.conf]</b></dt> 
<dd>default vault configuration file.</dd> 
<dt><i>bank/vault/<b>dirvish</b>/branch</i><b>[.conf]</b></dt> 
<dd>branch configuration file.</dd> 
<dt><i>bank/vault/<b>dirvish</b>/branch</i><b>.hist</b></dt> 
<dd>branch history file.</dd> 
<dt><i>bank/vault/image/</i><b>summary</b></dt> 
<dd>image creation summary.</dd> 
<dt><i>bank/vault/image/</i><b>log</b></dt> 
<dd>image creation log.</dd> 
<dt><i>bank/vault/image/</i><b>tree</b></dt> 
<dd>actual image of source directory tree.</dd> 
<dt><i>bank/vault/image/</i><b>rsync_error</b></dt> 
<dd>Error output from rsync if errors or warnings were detected.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>dirvish.conf(5)
dirvish-runall(8)
dirvish-expire(8)
dirvish-locate(8)
ssh(1)
rsync(1)
Time::ParseDate(3pm)
strftime(3)</pre> <h2>AUTHOR</h2>
<p>Dirvish was created by J.W. Schultz of Pegasystems Technologies.</p> <h2>BUGS AND ISSUES</h2>
<p>Fields set in configuration files will override command line options that have been set before the file is read. This behaviour while consistent may occasionally confuse. For this reason most command line options should be specified after any options that may cause a configuration file to be loaded.</p>
<p>In order to preserve permissions it is necessary for dirvish to run as root on the backup server.</p>
<p>The root user must have non-interactive ssh access to the client systems. It is not necessary that this access be as the root user on the client.</p>
<p>File ownership is preserved using numeric values so it is not necessary to have user accounts on the backup server. Making the vaults network accessible using protocols that map UIDs based on names instead of number could allow access controls on files to be violated.</p>
<p>Making the vaults writable by users will compromise the integrity of the backups. Therefore any access to the vaults by users should be done through a read-only mount.</p>
