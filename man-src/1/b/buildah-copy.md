---
title: "buildah-copy(1)"
name: "buildah-copy"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-copy/"
description: "buildah-copy – Copies the contents of a file, URL, or directory into a container's working directory."
---

<p>buildah-copy – Copies the contents of a file, URL, or directory into a container's working directory.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah copy container src [[src ...] dest]</code></pre><h2>DESCRIPTION</h2>
<p>Copies the contents of a file, URL, or a directory to a container's working directory or a specified location in the container. If a local directory is specified as a source, its <i>contents</i> are copied to the destination.</p>
 <h2>OPTIONS</h2>
<p><b>--add-history</b></p>

<p>Add an entry to the history which will note the digest of the added content. Defaults to false.</p>

<p>Note: You can also override the default value of --add-history by setting the BUILDAH_HISTORY environment variable. <b>export BUILDAH_HISTORY=true</b></p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) when connecting to registries for pulling images named with the <b>--from</b> flag. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--checksum</b> <i>checksum</i></p>

<p>Checksum the source content. The value of <i>checksum</i> must be a standard container digest string. Only supported for HTTP sources.</p>

<p><b>--chmod</b> <i>permissions</i></p>

<p>Sets the access permissions of the destination content. Accepts the numerical format. If <b>--from</b> is not used, defaults to <b>0755</b>.</p>

<p><b>--chown</b> <i>owner</i>:<i>group</i></p>

<p>Sets the user and group ownership of the destination content. If <b>--from</b> is not used, defaults to <b>0:0</b>.</p>

<p><b>--contextdir</b> <i>directory</i></p>

<p>Build context directory. Specifying a context directory causes Buildah to chroot into the context directory. This means copying files pointed at by symbolic links outside of the chroot will fail.</p>

<p><b>--exclude</b> <i>pattern</i></p>

<p>Exclude copying files matching the specified pattern. Option can be specified multiple times. See <a href="/docs/linux/man/5-containerignore/">containerignore</a>(5) for supported formats.</p>

<p><b>--from</b> <i>containerOrImage</i></p>

<p>Use the root directory of the specified working container or image as the root directory when resolving absolute source paths and the path of the context directory. If an image needs to be pulled, options recognized by <b>buildah pull</b> can be used. If <b>--chown</b> or <b>--chmod</b> are not used, permissions and ownership is preserved.</p>

<p><b>--ignorefile</b> <i>file</i></p>

<p>Path to an alternative .containerignore (.dockerignore) file. Requires --contextdir be specified.</p>

<p><b>--link</b></p>

<p>Create an independent image layer for the added files instead of modifying the working container's filesystem. If <b>buildah run</b> creates a file and <b>buildah copy --link</b> adds a file to the same path, the file from <b>buildah copy --link</b> will be present in the committed image. The --link layer is applied after all container filesystem changes at commit time.</p>

<p><b>--parents</b></p>

<p>Preserve leading directories in the paths of items being copied, relative to either the top of the build context, or to the &quot;pivot point&quot;, a location in the source path marked by a path component named &quot;.&quot; (i.e., where &quot;/./&quot; occurs in the path).</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>Refrain from printing a digest of the copied content.</p>

<p><b>--retry</b> <i>attempts</i></p>

<p>Number of times to retry in case of failure when performing pull of images from registry.</p>

<p>Defaults to <b>3</b>.</p>

<p><b>--retry-delay</b> <i>duration</i></p>

<p>Duration of delay between retry attempts in case of failure when performing pull of images from registry.</p>

<p>Defaults to <b>2s</b>.</p>

<p><b>--timestamp</b> <i>seconds</i></p>

<p>Set the timestamp (&quot;mtime&quot;) for added content to exactly this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) to help allow for deterministic builds.</p>

<p>The destination directory into which the content is being copied will most likely reflect the time at which the content was added to it.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require verification of certificates when pulling images referred to with the <b>--from</b>* flag (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>
 <h2>EXAMPLE</h2>
<p>buildah copy containerID '/myapp/app.conf' '/myapp/app.conf'</p>

<p>buildah copy --exclude=*<i>/</i>.md docs containerID 'docs' '/docs'</p>

<p>buildah copy --parents containerID './x/a.txt' './y/a.txt' '/parents'</p>

<p>buildah copy --chown myuser:mygroup containerID '/myapp/app.conf' '/myapp/app.conf'</p>

<p>buildah copy --chmod 660 containerID '/myapp/app.conf' '/myapp/app.conf'</p>

<p>buildah copy containerID '/home/myuser/myproject.go'</p>

<p>buildah copy containerID '/home/myuser/myfiles.tar' '/tmp'</p>

<p>buildah copy containerID '/tmp/workingdir' '/tmp/workingdir'</p>

<p>buildah copy containerID 'https://github.com/containers/buildah' '/tmp'</p>

<p>buildah copy containerID 'passwd' 'certs.d' /etc</p>
 <h2>FILES</h2> <h3>.containerignore/.dockerignore</h3>
<p>If the .containerignore/.dockerignore file exists in the context directory, <b>buildah copy</b> reads its contents. If both exist, then .containerignore is used.</p>

<p>When the <b>--ignorefile</b> option is specified Buildah reads it and uses it to decide which content to exclude when copying content into the working container.</p>

<p>Users can specify a series of Unix shell glob patterns in an ignore file to identify files/directories to exclude.</p>

<p>Buildah supports a special wildcard string <b>**</b> which matches any number of directories (including zero). For example, <b>**/*.go</b> will exclude all files that end with .go that are found in all directories.</p>

<p>Example .containerignore/.dockerignore file:</p>

<pre># here are files we want to exclude
*/*.c
**/output*
src
</pre>

<p><b>*/*.c</b> Excludes files and directories whose names end with .c in any top level subdirectory. For example, the source file include/rootless.c.</p>

<p><b>**/output*</b> Excludes files and directories starting with <b>output</b> from any directory.</p>

<p><b>src</b> Excludes files named src and the directory src as well as any content in it.</p>

<p>Lines starting with ! (exclamation mark) can be used to make exceptions to exclusions. The following is an example .containerignore/.dockerignore file that uses this mechanism:</p>

<pre>*.doc
!Help.doc
</pre>

<p>Exclude all doc files except Help.doc when copying content into the container.</p>

<p>This functionality is compatible with the handling of .containerignore files described here:</p>

<p>https://github.com/containers/common/blob/main/docs/containerignore.5.md</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), <a href="/docs/linux/man/5-containerignore/">containerignore</a>(5)</p>
