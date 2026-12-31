---

title: "oz-generate-icicle(1)"
name: "oz-generate-icicle"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oz-generate-icicle/"
description: "oz-generate-icicle – tool to generate an ICICLE (package manifest) of a disk image"
---

<p>oz-generate-icicle – tool to generate an ICICLE (package manifest) of a disk image</p>
 <h2>SYNOPSIS</h2>
<pre><code>oz-generate-icicle [OPTIONS] &lt;tdl-file&gt; &lt;libvirt-xml-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tool to generate a package manifest (also called ICICLE) from a disk image. This program can be used as a counterpart to oz-install, though it does not have to be used in conjunction.</p>
<p>Note that oz-generate-icicle does the actual work using a combination of KVM and libvirt, so both of these must be available (and working) for oz-generate-icicle to have a chance to succeed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;config&gt;</b></dt> 
<dd>Get the configuration from config file <b>config</b>, instead of the default /etc/oz/oz.cfg. If neither one exists, Oz will use sensible defaults. The config file is in standard ini format; for an explanation of the sections and keys, see the <b>CONFIGURATION FILE</b> section.</dd> 
<dt><b>-d &lt;loglevel&gt;</b></dt> 
<dd>Turn on debugging output to level <b>loglevel</b>. The log levels are:</dd>
</dl> <dl> 
<dt>0 - errors only (this is the default)</dt> 
 
<dt>1 - errors and warnings</dt> 
 
<dt>2 - errors, warnings, and information</dt> 
 
<dt>3 - all messages</dt> 
 
<dt>4 - all messages, prepended with the level and classname</dt> 

</dl> <dl> 
<dt><b>-h</b></dt> 
<dd>Print a short help message.</dd> 
<dt><b>-i &lt;icicle&gt;</b></dt> 
<dd>oz-generate-icicle will normally write the ICICLE XML to stdout. To have oz-generate-icicle write the ICICLE to a file instead, use this option.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The Oz configuration file is in standard INI format with several sections. If any section or configuration key is missing, Oz will use a sensible default. For true/false configuration keys, the values of &quot;true&quot;, &quot;True&quot;, &quot;yes&quot;, or &quot;Yes&quot; can be used to turn the option on, and &quot;false&quot;, &quot;False&quot;, &quot;no&quot;, or &quot;No&quot; can be used to turn the behavior off. The configuration file should have the following form:</p>

<pre>[paths]
output_dir = /var/lib/libvirt/images
data_dir = /var/lib/oz
screenshot_dir = .
sshprivkey = /etc/oz/id_rsa-icicle-gen
[libvirt]
uri = qemu:///system
type = kvm
bridge_name = virbr0
cpus = 1
memory = 1024
image_type = raw
[cache]
original_media = yes
modified_media = no
jeos = no
[icicle]
safe_generation = no</pre><p>The <b>paths</b> section defines the paths that Oz will use for storing data. The <b>output_dir</b> key describes where to store the images after they are built, and the <b>data_dir</b> key describes where to cache install media and use temporary storage. Both locations must have a decent amount of free disk space in order for Oz to work properly. The <b>screenshot_dir</b> key describes where to store screenshots of failed installs. The <b>sshprivkey</b> key describes where the ssh keys are stored, which are required by Oz to do customization of the image.</p>
<p>The <b>libvirt</b> section allows some manipulation of how Oz uses libvirt. The <b>uri</b> key describes the libvirt URI to use to do the guest installation. The <b>type</b> key defines what type of virtualization to use. The <b>bridge_name</b> key defines which bridge Oz should place the guests that it launches on. The <b>cpus</b> key defines how many cpus should be used inside the virtual machine. The <b>memory</b> key defines how much memory (in megabytes) should be used inside the virtual machine. The <b>image_type</b> key defines which output disk type should be used; this can be any value that libvirt supports.</p>
<p>The <b>cache</b> section allows some manipulation of how Oz caches data. The caching of data in Oz is a tradeoff between installation time and storage space. The <b>original_media</b> key tells Oz to cache the original installation media so that it does not have to download it the next time an install for the same operating system is requested. The <b>modified_media</b> key tells Oz to cache the oz-modified installation media so that it does not have to download and modify it the next time an install for the same operating system is requested. The <b>jeos</b> key tells Oz to cache the installed operating system after installation. This can significantly speed up subsequent installation of the same operating system, with the additional downside of the operating system getting out-of-date with respect to security updates. Use with care.</p>
<p>The <b>icicle</b> section allows some manipulation of how Oz generates ICICLE output. ICICLE is a package manifest that can optionally be generated at the end of installs. The <b>safe_generation</b> key controls whether Oz uses a throwaway overlay file while generating the ICICLE. If it is set to &quot;no&quot; (the default), then Oz will boot up the guest at the end of the install and run the appropriate commands to generate the ICICLE. If it is set to &quot;yes&quot;, then Oz will use a throwaway overlay file while generating the ICICLE. After the ICICLE is generated, Oz will delete the backing file, leaving the original disk image pristine.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-oz-install/">oz-install</a>(1), <a href="/docs/linux/man/1-oz-customize/">oz-customize</a>(1), <a href="/docs/linux/man/1-oz-cleanup-cache/">oz-cleanup-cache</a>(1), <a href="/docs/linux/man/1-oz-examples/">oz-examples</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Chris Lalancette &lt;clalancette@gmail.com&gt;</p>
