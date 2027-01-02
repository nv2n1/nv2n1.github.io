---
title: "umoci-config(1)"
name: "umoci-config"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-config/"
description: "umoci config – Modifies the configuration of an OCI image"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci config - Modifies the configuration of an OCI image</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci config --image=image[:tag] [--tag=new-tag] [--no-history] [--history.comment=comment] [--history.created_by=created_by] [--history.author=author] [--history-created=date] [--clear=value] [--config.user=value] [--config.exposedports=value] [--config.env=value] [--config.entrypoint=value] [--config.cmd=value] [--config.volume=value] [--config.label=value] [--config.workingdir=value] [--created=value] [--author=value] [--platform.os=value] [--platform.arch=value] [--manifest.annotation=value]</code></pre><h2>DESCRIPTION</h2>
<p>Modify the configuration and manifest data for a particular tagged OCI image -- <b>overwriting it unless you specify --tag</b>. If <b>--no-history</b> was not specified, a history entry is appended to the tagged OCI image for this change (with the various <b>--history.</b> flags controlling the values used). To view the history, see <b>umoci-stat</b>(1).</p>

<p>Note that the original image tag (the argument to <b>--image</b>) will <b>not</b> be modified unless the target of <b>umoci-config</b>(1) is the original image tag.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The source tagged OCI image whose config will be modified. <i>image</i> must be <br/> a path to a valid OCI image and <i>tag</i> must be a valid tag in the image. If <br/> <i>tag</i> is not provided it defaults to &quot;latest&quot;.</p>

<p><b>--tag</b>=<i>new-tag</i> <br/> Tag name for the modified image, if unspecified then the original tag <br/> provided to <b>--image</b> will be clobbered.</p>

<p><b>--no-history</b> <br/> Causes no history entry to be added for this operation.</p>

<p><b>--history.comment</b>=<i>comment</i> <br/> Comment for the history entry corresponding to this modification of the image <br/> configuration. If unspecified, <b>umoci</b>(1) will generate an <br/> implementation-dependent value.</p>

<p><b>--history.created_by</b>=<i>created_by</i> <br/> CreatedBy entry for the history entry corresponding to this modification of <br/> the image configuration. If unspecified, <b>umoci</b>(1) will generate an <br/> implementation-dependent value.</p>

<p><b>--history.author</b>=<i>author</i> <br/> Author value for the history entry corresponding to this modification of the <br/> image configuration. If unspecified, this value will be the image's author <br/> value <b>after</b> any modifications were made by this call of <br/> <b>umoci-config</b>(1).</p>

<p><b>--history-created</b>=<i>date</i> <br/> Creation date for the history entry corresponding to this modifications of <br/> the image configuration. This must be an ISO8601 formatted timestamp (see <br/> <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). If unspecified, the current time is used.</p>

<p><b>--clear</b>=<i>value</i> <br/> Removes all pre-existing entries for a given set or list configuration option <br/> (it will not undo any modification made by this call of <b>umoci-config</b>(1)). <br/> The valid values of <i>value</i> are:</p>

<pre>* config.labels
* manifest.annotations
* config.exposedports
* config.env
* config.entrypoint
* config.cmd
* config.volume
</pre>

<p>The following commands all set their corresponding values in the configuration or image manifest. For more information see the OCI image specification ⟨https://github.com/opencontainers/image-spec⟩.</p>
<ul> <li><b>--config.user</b>=<i>value</i></li> <li><b>--config.exposedports</b>=<i>value</i></li> <li><b>--config.env</b>=<i>value</i></li> <li><b>--config.entrypoint</b>=<i>value</i></li> <li><b>--config.cmd</b>=<i>value</i></li> <li><b>--config.volume</b>=<i>value</i></li> <li><b>--config.label</b>=<i>value</i></li> <li><b>--config.workingdir</b>=<i>value</i></li> <li><b>--created</b>=<i>value</i></li> <li><b>--author</b>=<i>value</i></li> <li><b>--platform.os</b>=<i>value</i> (can also be set with <b>--os</b>)</li> <li><b>--platform.arch</b>=<i>value</i> (can also be set with <b>--architecture</b>)</li> <li><b>--manifest.annotation</b>=<i>value</i>   </li>
</ul> <h2>EXAMPLE</h2>
<p>The following modifies an OCI image configuration in various ways, and overwrites the original tag with the new image.</p>

<pre>% umoci config --image image:tag --clear=config.env --config.env=&quot;VARIABLE=true&quot; \
	--config.user=&quot;user:group&quot; --config.entrypoint=cat --config.cmd=/proc/self/stat \
	--config.label=&quot;com.cyphar.umoci=true&quot; --author=&quot;Aleksa Sarai &lt;cyphar@cyphar.com&gt;&quot; \
	--platform.os=&quot;linux&quot; --platform.arch=&quot;amd64&quot; --created=&quot;$(date --iso-8601=seconds)&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1)</p>
