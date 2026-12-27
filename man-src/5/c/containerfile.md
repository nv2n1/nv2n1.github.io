---
title: "Containerfile(5)"
name: "containerfile"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containerfile/"
description: "Containerfile(Dockerfile) – automate the steps of creating a container image"
---

<p>Containerfile(Dockerfile) – automate the steps of creating a container image</p>

 <h2>INTRODUCTION</h2>
<p>The <b>Containerfile</b> is a configuration file that automates the steps of creating a container image. It is similar to a Makefile. Container engines (Podman, Buildah, Docker) read instructions from the <b>Containerfile</b> to automate the steps otherwise performed manually to create an image. To build an image, create a file called <b>Containerfile</b>.</p>

<p>The <b>Containerfile</b> describes the steps taken to assemble the image. When the <b>Containerfile</b> has been created, call the <b>buildah build</b>, <b>podman build</b>, <b>docker build</b> command, using the path of context directory that contains <b>Containerfile</b> as the argument. Podman and Buildah default to <b>Containerfile</b> and will fall back to <b>Dockerfile</b>. Docker only will search for <b>Dockerfile</b> in the context directory.</p>

<p><b>Dockerfile</b> is an alternate name for the same object. <b>Containerfile</b> and <b>Dockerfile</b> support the same syntax.</p>

 <h2>SYNOPSIS</h2>
<p>INSTRUCTION arguments</p><p>For example:</p><p>FROM image</p><h2>DESCRIPTION</h2>
<p>A Containerfile is a file that automates the steps of creating a container image. A Containerfile is similar to a Makefile.</p>

 <h2>USAGE</h2>
<pre>  buildah build .
  podman build .
</pre>

<p>-- Runs the steps and commits them, building a final image. <br/> The path to the source repository defines where to find the context of the <br/> build.</p>

<pre>  buildah build -t repository/tag .
  podman build -t repository/tag .
</pre>

<p>-- specifies a repository and tag at which to save the new image if the build <br/> succeeds. The container engine runs the steps one-by-one, committing the result <br/> to a new image if necessary, before finally outputting the ID of the new <br/> image.</p>

<p>Container engines reuse intermediate images whenever possible. This significantly <br/> accelerates the <i>build</i> process.</p>

 <h2>FORMAT</h2>
<p><b>FROM image [AS &lt;name&gt;]</b></p>

<p><b>FROM image:tag [AS &lt;name&gt;]</b></p>

<p><b>FROM image@digest [AS &lt;name&gt;]</b></p>

<p>-- The <b>FROM</b> instruction sets the base image for subsequent instructions. A <br/> valid Containerfile must have either <b>ARG</b> or <b>FROM</b> as its first instruction. <br/> If <b>FROM</b> is not the first instruction in the file, it may only be preceded by <br/> one or more ARG instructions, which declare arguments that are used in the next FROM line in the Containerfile. <br/> The image can be any valid image. It is easy to start by pulling an image from the public <br/> repositories.</p>

<p>-- <b>FROM</b> must appear at least once in the Containerfile.</p>

<p>-- <b>FROM</b> The first <b>FROM</b> command must come before all other instructions in <br/> the Containerfile except <b>ARG</b></p>

<p>-- <b>FROM</b> may appear multiple times within a single Containerfile in order to create <br/> multiple images. Make a note of the last image ID output by the commit before <br/> each new <b>FROM</b> command.</p>

<p>-- If no tag is given to the <b>FROM</b> instruction, container engines apply the <br/> <b>latest</b> tag. If the used tag does not exist, an error is returned.</p>

<p>-- If no digest is given to the <b>FROM</b> instruction, container engines apply the <br/> <b>latest</b> tag. If the used tag does not exist, an error is returned.</p>

<p>-- A name can be assigned to a build stage by adding <b>AS name</b> to the instruction. <br/> The name can be referenced later in the Containerfile using the <b>FROM</b> or <b>COPY --from=</b> instructions.</p>

<p><b>MAINTAINER</b> <br/> -- <b>MAINTAINER</b> sets the Author field for the generated images. <br/> Useful for providing users with an email or url for support.</p>

<p><b>RUN</b> <br/> -- <b>RUN</b> has two forms:</p>

<pre>  # the command is run in a shell - /bin/sh -c
  RUN &lt;command&gt;
  # Executable form
  RUN [&quot;executable&quot;, &quot;param1&quot;, &quot;param2&quot;]
</pre>

<p><b>RUN mounts</b></p>

<p><b>--mount</b>=<i>type=TYPE,TYPE-SPECIFIC-OPTION[,...]</i></p>

<p>Attach a filesystem mount to the container</p>

<p>Current supported mount TYPES are bind, cache, secret and tmpfs.</p>

<pre>   e.g.
   mount=type=bind,source=/path/on/host,destination=/path/in/container,relabel=shared
   mount=type=tmpfs,tmpfs-size=512M,destination=/path/in/container
   mount=type=secret,id=mysecret cat /run/secrets/mysecret
   Common Options:
      * src, source: mount source spec for bind and volume. Mandatory for bind. If `from` is specified, `src` is the subpath in the `from` field.
      * dst, destination, target: mount destination spec.
      * ro, read-only: true (default) or false.
   Options specific to bind:
      * bind-propagation: shared, slave, private, rshared, rslave, or rprivate(default). See also mount(2).
      * bind-nonrecursive: do not setup a recursive bind mount.  By default it is recursive.
      * from: stage or image name for the root of the source. Defaults to the build context.
      * relabel=shared, z: Relabels src content with a shared label.
      * relabel=private, Z: Relabels src content with a private label.
      Labeling systems like SELinux require proper labels on the bind mounted content mounted into a container. Without a label, the security system might prevent the processes running in side the container from using the content. By default, container engines do not change the labels set by the OS. The relabel flag tells the engine to relabel file objects on the shared mountz.
      The relabel=shared and z options tell the engine that two or more containers will share the mount content. The engine labels the content with a shared content label.
      The relabel=private and Z options tell the engine to label the content with a private unshared label. Only the current container can use a private mount.
      Relabeling walks the file system under the mount and changes the label on each file, if the mount has thousands of inodes, this process takes a long time, delaying the start of the container.
      * rw, read-write: allows writes on the mount.
   Options specific to tmpfs:
      * tmpfs-size: Size of the tmpfs mount in bytes. Unlimited by default in Linux.
      * tmpfs-mode: File mode of the tmpfs in octal. (e.g. 700 or 0700.) Defaults to 1777 in Linux.
      * tmpcopyup: Path that is shadowed by the tmpfs mount is recursively copied up to the tmpfs itself.
Options specific to cache:
      * id: Create a separate cache directory for a particular id.
      * mode: File mode for new cache directory in octal. Default 0755.
      * ro, readonly: read only cache if set.
      * uid: uid for cache directory.
      * gid: gid for cache directory.
      * from: stage name for the root of the source. Defaults to host cache directory.
      * rw, read-write: allows writes on the mount.
</pre>

<p><b>RUN --network</b></p>

<p><b>RUN --network</b> allows control over which networking environment the command is run in.</p>

<p>Syntax: <b>--network=&lt;TYPE&gt;</b></p>

<p><b>Network types</b></p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> </tr> <tr> <td>⟨#run---networkdefault⟩ (default)</td> <td>Run in the default network.</td> </tr> <tr> </tr> <tr> <td>⟨#run---networknone⟩</td> <td>Run with no network access.</td> </tr> <tr> </tr> <tr> <td>⟨#run---networkhost⟩</td> <td>Run in the host's network environment.</td> </tr>
</table>
 <h3>RUN --network=default</h3>
<p>Equivalent to not supplying a flag at all, the command is run in the default network for the build.</p>
 <h3>RUN --network=none</h3>
<p>The command is run with no network access (<b>lo</b> is still available, but is isolated to this process).</p>
 <h3>Example: isolating external effects</h3>
<pre>FROM python:3.6
ADD mypackage.tgz wheels/
RUN --network=none pip install --find-links wheels mypackage
</pre>

<p><b>pip</b> will only be able to install the packages provided in the tarfile, which can be controlled by an earlier build stage.</p>
 <h3>RUN --network=host</h3>
<p>The command is run in the host's network environment (similar to <b>buildah build --network=host</b>, but on a per-instruction basis)</p>

<p><b>RUN Secrets</b></p>

<p>The RUN command has a feature to allow the passing of secret information into the image build. These secrets files can be used during the RUN command but are not committed to the final image. The <b>RUN</b> command supports the <b>--mount</b> option to identify the secret file. A secret file from the host is mounted into the container while the image is being built.</p>

<p>Container engines pass secret the secret file into the build using the <b>--secret</b> flag.</p>

<p><b>--mount</b>=<i>type=secret,TYPE-SPECIFIC-OPTION[,...]</i></p>
<ul> <li><b>id</b> is the identifier for the secret passed into the <b>buildah build --secret</b> or <b>podman build --secret</b>. This identifier is associated with the RUN --mount identifier to use in the Containerfile.</li> <li><b>dst</b>|<b>target</b>|<b>destination</b> rename the secret file to a specific file in the Containerfile RUN command to use.</li> <li><b>type=secret</b> tells the --mount command that it is mounting in a secret file  <pre># shows secret from default secret location:
RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret
    </pre>  <pre># shows secret from custom secret location:
RUN --mount=type=secret,id=mysecret,dst=/foobar cat /foobar
    </pre>  </li>
</ul>
<p>The secret needs to be passed to the build using the --secret flag. The final image built does not container the secret file:</p>

<pre> buildah build --no-cache --secret id=mysecret,src=mysecret.txt .
</pre>

<p>-- The <b>RUN</b> instruction executes any commands in a new layer on top of the current <br/> image and commits the results. The committed image is used for the next step in <br/> Containerfile.</p>

<p>-- Layering <b>RUN</b> instructions and generating commits conforms to the core <br/> concepts of container engines where commits are cheap and containers can be created from <br/> any point in the history of an image. This is similar to source control. The <br/> exec form makes it possible to avoid shell string munging. The exec form makes <br/> it possible to <b>RUN</b> commands using a base image that does not contain <b>/bin/sh</b>.</p>

<p>Note that the exec form is parsed as a JSON array, which means that you must <br/> use double-quotes (&quot;) around words, not single-quotes (').</p>

<p><b>CMD</b> <br/> -- <b>CMD</b> has three forms:</p>

<pre>  # Executable form
  CMD [&quot;executable&quot;, &quot;param1&quot;, &quot;param2&quot;]`
  # Provide default arguments to ENTRYPOINT
  CMD [&quot;param1&quot;, &quot;param2&quot;]`
  # the command is run in a shell - /bin/sh -c
  CMD command param1 param2
</pre>

<p>-- There should be only one <b>CMD</b> in a Containerfile. If more than one <b>CMD</b> is listed, only <br/> the last <b>CMD</b> takes effect. <br/> The main purpose of a <b>CMD</b> is to provide defaults for an executing container. <br/> These defaults may include an executable, or they can omit the executable. If <br/> they omit the executable, an <b>ENTRYPOINT</b> must be specified. <br/> When used in the shell or exec formats, the <b>CMD</b> instruction sets the command to <br/> be executed when running the image. <br/> If you use the shell form of the <b>CMD</b>, the <b>&lt;command&gt;</b> executes in <b>/bin/sh -c</b>:</p>

<p>Note that the exec form is parsed as a JSON array, which means that you must <br/> use double-quotes (&quot;) around words, not single-quotes (').</p>

<pre>  FROM ubuntu
  CMD echo &quot;This is a test.&quot; | wc -
</pre>

<p>-- If you run <b>command</b> without a shell, then you must express the command as a <br/> JSON array and give the full path to the executable. This array form is the <br/> preferred form of <b>CMD</b>. All additional parameters must be individually expressed <br/> as strings in the array:</p>

<pre>  FROM ubuntu
  CMD [&quot;/usr/bin/wc&quot;,&quot;--help&quot;]
</pre>

<p>-- To make the container run the same executable every time, use <b>ENTRYPOINT</b> in <br/> combination with <b>CMD</b>. <br/> If the user specifies arguments to <b>podman run</b> or <b>docker run</b>, the specified commands <br/> override the default in <b>CMD</b>. <br/> Do not confuse <b>RUN</b> with <b>CMD</b>. <b>RUN</b> runs a command and commits the result. <br/> <b>CMD</b> executes nothing at build time, but specifies the intended command for <br/> the image.</p>

<p><b>LABEL</b> <br/> -- <b>LABEL &lt;key&gt;=&lt;value&gt; [&lt;key&gt;=&lt;value&gt; ...]</b>or</p>

<pre>  LABEL &lt;key&gt;[ &lt;value&gt;]
  LABEL &lt;key&gt;[ &lt;value&gt;]
  ...
</pre>

<p>The <b>LABEL</b> instruction adds metadata to an image. A <b>LABEL</b> is a <br/> key-value pair. To specify a <b>LABEL</b> without a value, simply use an empty <br/> string. To include spaces within a <b>LABEL</b> value, use quotes and <br/> backslashes as you would in command-line parsing.</p>

<pre>  LABEL com.example.vendor=&quot;ACME Incorporated&quot;
  LABEL com.example.vendor &quot;ACME Incorporated&quot;
  LABEL com.example.vendor.is-beta &quot;&quot;
  LABEL com.example.vendor.is-beta=
  LABEL com.example.vendor.is-beta=&quot;&quot;
</pre>

<p>An image can have more than one label. To specify multiple labels, separate <br/> each key-value pair by a space.</p>

<p>Labels are additive including <b>LABEL</b>s in <b>FROM</b> images. As the system <br/> encounters and then applies a new label, new <b>key</b>s override any previous <br/> labels with identical keys.</p>

<p>To display an image's labels, use the <b>buildah inspect</b> command.</p>

<p><b>EXPOSE</b> <br/> -- <b>EXPOSE &lt;port&gt; [&lt;port&gt;...]</b> <br/> The <b>EXPOSE</b> instruction informs the container engine that the container listens on the <br/> specified network ports at runtime. The container engine uses this information to <br/> interconnect containers using links and to set up port redirection on the host <br/> system.</p>

<p><b>ENV</b> <br/> -- <b>ENV &lt;key&gt; &lt;value&gt;</b> <br/> The <b>ENV</b> instruction sets the environment variable to <br/> the value <b>&lt;value&gt;</b>. This value is passed to all future <br/> <b>RUN</b>, <b>ENTRYPOINT</b>, and <b>CMD</b> instructions. This is <br/> functionally equivalent to prefixing the command with <b>&lt;key&gt;=&lt;value&gt;</b>. The <br/> environment variables that are set with <b>ENV</b> persist when a container is run <br/> from the resulting image. Use <b>podman inspect</b> to inspect these values, and <br/> change them using <b>podman run --env &lt;key&gt;=&lt;value&gt;</b>.</p>

<p>Note that setting &quot;<b>ENV DEBIAN_FRONTEND=noninteractive</b>&quot; may cause <br/> unintended consequences, because it will persist when the container is run <br/> interactively, as with the following command: <b>podman run -t -i image bash</b></p>

<p><b>ADD</b> <br/> -- <b>ADD</b> has two forms:</p>

<pre>  ADD &lt;src&gt; &lt;dest&gt;
  # Required for paths with whitespace
  ADD [&quot;&lt;src&gt;&quot;,... &quot;&lt;dest&gt;&quot;]
</pre>

<p>The <b>ADD</b> instruction copies new files, directories <br/> or remote file URLs to the filesystem of the container at path <b>&lt;dest&gt;</b>. <br/> Multiple <b>&lt;src&gt;</b> resources may be specified but if they are files or directories <br/> then they must be relative to the source directory that is being built <br/> (the context of the build). The <b>&lt;dest&gt;</b> is the absolute path, or path relative <br/> to <b>WORKDIR</b>, into which the source is copied inside the target container. <br/> If the <b>&lt;src&gt;</b> argument is a local file in a recognized compression format <br/> (tar, gzip, bzip2, etc) then it is unpacked at the specified <b>&lt;dest&gt;</b> in the <br/> container's filesystem. Note that only local compressed files will be unpacked, <br/> i.e., the URL download and archive unpacking features cannot be used together. <br/> All new directories are created with mode 0755 and with the uid and gid of <b>0</b>.</p>

<p><b>COPY</b> <br/> -- <b>COPY</b> has two forms:</p>

<pre>  COPY [--chown=&lt;user&gt;:&lt;group&gt;] [--chmod=&lt;mode&gt;] &lt;src&gt; &lt;dest&gt;
  # Required for paths with whitespace
  COPY [--chown=&lt;user&gt;:&lt;group&gt;] [--chmod=&lt;mode&gt;] [&quot;&lt;src&gt;&quot;,... &quot;&lt;dest&gt;&quot;]
</pre>

<p>The <b>COPY</b> instruction copies new files from <b>&lt;src&gt;</b> and <br/> adds them to the filesystem of the container at path . The <b>&lt;src&gt;</b> must be <br/> the path to a file or directory relative to the source directory that is <br/> being built (the context of the build) or a remote file URL. The <b>&lt;dest&gt;</b> is an <br/> absolute path, or a path relative to <b>WORKDIR</b>, into which the source will <br/> be copied inside the target container. If you <b>COPY</b> an archive file it will <br/> land in the container exactly as it appears in the build context without any <br/> attempt to unpack it. All new files and directories are created with mode <b>0755</b> <br/> and with the uid and gid of <b>0</b>.</p>

<p><b>--chown=&lt;user&gt;:&lt;group&gt;</b> changes the ownership of new files and directories. <br/> Supports names, if defined in the containers <b>/etc/passwd</b> and <b>/etc/groups</b> files, or using <br/> uid and gid integers. The build will fail if a user or group name can't be mapped in the container. <br/> Numeric id's are set without looking them up in the container.</p>

<p><b>--chmod=&lt;mode&gt;</b> changes the mode of new files and directories.</p>

<p>The optional flag <b>--from=name</b> can be used to copy files from a named previous build stage. It <br/> changes the context of <b>&lt;src&gt;</b> from the build context to the named build stage.</p>

<p><b>ENTRYPOINT</b> <br/> -- <b>ENTRYPOINT</b> has two forms:</p>

<pre>  # executable form
  ENTRYPOINT [&quot;executable&quot;, &quot;param1&quot;, &quot;param2&quot;]`
  # run command in a shell - /bin/sh -c
  ENTRYPOINT command param1 param2
</pre>

<p>-- An <b>ENTRYPOINT</b> helps you configure a <br/> container that can be run as an executable. When you specify an <b>ENTRYPOINT</b>, <br/> the whole container runs as if it was only that executable. The <b>ENTRYPOINT</b> <br/> instruction adds an entry command that is not overwritten when arguments are <br/> passed to <b>podman run</b>. This is different from the behavior of <b>CMD</b>. This allows <br/> arguments to be passed to the entrypoint, for instance <b>podman run &lt;image&gt; -d</b> <br/> passes the -d argument to the <b>ENTRYPOINT</b>. Specify parameters either in the <br/> <b>ENTRYPOINT</b> JSON array (as in the preferred exec form above), or by using a <b>CMD</b> <br/> statement. Parameters in the <b>ENTRYPOINT</b> are not overwritten by the <b>podman run</b> arguments. Parameters specified via <b>CMD</b> are overwritten by <b>podman run</b> arguments. Specify a plain string for the <b>ENTRYPOINT</b>, and it will execute in <br/> <b>/bin/sh -c</b>, like a <b>CMD</b> instruction:</p>

<pre>  FROM ubuntu
  ENTRYPOINT wc -l -
</pre>

<p>This means that the Containerfile's image always takes stdin as input (that's <br/> what &quot;-&quot; means), and prints the number of lines (that's what &quot;-l&quot; means). To <br/> make this optional but default, use a <b>CMD</b>:</p>

<pre>  FROM ubuntu
  CMD [&quot;-l&quot;, &quot;-&quot;]
  ENTRYPOINT [&quot;/usr/bin/wc&quot;]
</pre>

<p><b>VOLUME</b> <br/> -- <b>VOLUME [&quot;/data&quot;]</b> <br/> The <b>VOLUME</b> instruction creates a mount point with the specified name and marks <br/> it as holding externally-mounted volumes from the native host or from other <br/> containers.</p>

<p><b>USER</b> <br/> -- <b>USER daemon</b> <br/> Sets the username or UID used for running subsequent commands.</p>

<p>The <b>USER</b> instruction can optionally be used to set the group or GID. The <br/> following examples are all valid: <br/> USER [user | user:group | uid | uid:gid | user:gid | uid:group ]</p>

<p>Until the <b>USER</b> instruction is set, instructions will be run as root. The USER <br/> instruction can be used any number of times in a Containerfile, and will only affect <br/> subsequent commands.</p>

<p><b>WORKDIR</b> <br/> -- <b>WORKDIR /path/to/workdir</b> <br/> The <b>WORKDIR</b> instruction sets the working directory for the <b>RUN</b>, <b>CMD</b>, <br/> <b>ENTRYPOINT</b>, <b>COPY</b> and <b>ADD</b> Containerfile commands that follow it. It can <br/> be used multiple times in a single Containerfile. Relative paths are defined <br/> relative to the path of the previous <b>WORKDIR</b> instruction. For example:</p>

<pre>  WORKDIR /a
  WORKDIR b
  WORKDIR c
  RUN pwd
</pre>

<p>In the above example, the output of the <b>pwd</b> command is <b>a/b/c</b>.</p>

<p><b>ARG</b> <br/> -- <b>ARG &lt;name&gt;[=&lt;default value&gt;]</b></p>

<p>The <b>ARG</b> instruction defines a variable that users can pass at build-time to <br/> the builder with the <b>podman build</b> and <b>buildah build</b> commands using the <br/> <b>--build-arg &lt;varname&gt;=&lt;value&gt;</b> flag. If a user specifies a build argument that <br/> was not defined in the Containerfile, the build outputs a warning.</p>

<p>Note that a second FROM in a Containerfile sets the values associated with an <br/> Arg variable to nil and they must be reset if they are to be used later in <br/> the Containerfile</p>

<pre>  [Warning] One or more build-args [foo] were not consumed
</pre>

<p>The Containerfile author can define a single variable by specifying <b>ARG</b> once or many <br/> variables by specifying <b>ARG</b> more than once. For example, a valid Containerfile:</p>

<pre>  FROM busybox
  ARG user1
  ARG buildno
  ...
</pre>

<p>A Containerfile author may optionally specify a default value for an <b>ARG</b> instruction:</p>

<pre>  FROM busybox
  ARG user1=someuser
  ARG buildno=1
  ...
</pre>

<p>If an <b>ARG</b> value has a default and if there is no value passed at build-time, the <br/> builder uses the default.</p>

<p>An <b>ARG</b> variable definition comes into effect from the line on which it is <br/> defined in the <b>Containerfile</b> not from the argument's use on the command-line or <br/> elsewhere. For example, consider this Containerfile:</p>

<pre>  1 FROM busybox
  2 USER ${user:-some_user}
  3 ARG user
  4 USER $user
  ...
</pre>

<p>A user builds this file by calling:</p>

<pre>  $ podman build --build-arg user=what_user Containerfile
</pre>

<p>The <b>USER</b> at line 2 evaluates to <b>some_user</b> as the <b>user</b> variable is defined on the <br/> subsequent line 3. The <b>USER</b> at line 4 evaluates to <b>what_user</b> as <b>user</b> is <br/> defined and the <b>what_user</b> value was passed on the command line. Prior to its definition by an <br/> <b>ARG</b> instruction, any use of a variable results in an empty string.</p>

 
<p><b>Warning:</b> It is not recommended to use build-time variables for <br/> passing secrets like github keys, user credentials etc. Build-time variable <br/> values are visible to any user of the image with the <b>podman history</b> command.</p>
 
<p>You can use an <b>ARG</b> or an <b>ENV</b> instruction to specify variables that are <br/> available to the <b>RUN</b> instruction. Environment variables defined using the <br/> <b>ENV</b> instruction always override an <b>ARG</b> instruction of the same name. Consider <br/> this Containerfile with an <b>ENV</b> and <b>ARG</b> instruction.</p>

<pre>  1 FROM ubuntu
  2 ARG CONT_IMG_VER
  3 ENV CONT_IMG_VER=v1.0.0
  4 RUN echo $CONT_IMG_VER
</pre>

<p>Then, assume this image is built with this command:</p>

<pre>  $ podman build --build-arg CONT_IMG_VER=v2.0.1 Containerfile
</pre>

<p>In this case, the <b>RUN</b> instruction uses <b>v1.0.0</b> instead of the <b>ARG</b> setting <br/> passed by the user:<b>v2.0.1</b> This behavior is similar to a shell <br/> script where a locally scoped variable overrides the variables passed as <br/> arguments or inherited from environment, from its point of definition.</p>

<p>Using the example above but a different <b>ENV</b> specification you can create more <br/> useful interactions between <b>ARG</b> and <b>ENV</b> instructions:</p>

<pre>  1 FROM ubuntu
  2 ARG CONT_IMG_VER
  3 ENV CONT_IMG_VER=${CONT_IMG_VER:-v1.0.0}
  4 RUN echo $CONT_IMG_VER
</pre>

<p>Unlike an <b>ARG</b> instruction, <b>ENV</b> values are always persisted in the built <br/> image. Consider a <b>podman build</b> without the --build-arg flag:</p>

<pre>  $ podman build Containerfile
</pre>

<p>Using this Containerfile example, <b>CONT_IMG_VER</b> is still persisted in the image but <br/> its value would be <b>v1.0.0</b> as it is the default set in line 3 by the <b>ENV</b> instruction.</p>

<p>The variable expansion technique in this example allows you to pass arguments <br/> from the command line and persist them in the final image by leveraging the <br/> <b>ENV</b> instruction. Variable expansion is only supported for a limited set of <br/> Containerfile instructions. ⟨#environment-replacement⟩</p>

<p>Container engines have a set of predefined <b>ARG</b> variables that you can use without a <br/> corresponding <b>ARG</b> instruction in the Containerfile.</p>
<ul> <li><b>HTTP_PROXY</b></li> <li><b>http_proxy</b></li> <li><b>HTTPS_PROXY</b></li> <li><b>https_proxy</b></li> <li><b>FTP_PROXY</b></li> <li><b>ftp_proxy</b></li> <li><b>NO_PROXY</b></li> <li><b>no_proxy</b></li> <li><b>ALL_PROXY</b></li> <li><b>all_proxy</b>  </li>
</ul>
<p>To use these, pass them on the command line using <b>--build-arg</b> flag, for <br/> example:</p>

<pre>  $ podman build --build-arg HTTPS_PROXY=https://my-proxy.example.com .
</pre>

<p><b>Platform/OS/Arch ARG</b> <br/> -- <b>ARG &lt;name&gt;</b></p>

<p>When building multi-arch manifest-lists or images for a foreign-architecture, <br/> it's often helpful to have access to platform details within the <b>Containerfile</b>. <br/> For example, when using a <b>RUN curl ...</b> command to install OS/Arch specific <br/> binary into the image. Or, if certain <b>RUN</b> operations are known incompatible <br/> or non-performant when emulating a specific architecture.</p>

<p>There are several named <b>ARG</b> variables available. The purpose of each should be <br/> self-evident by its name. <i>However</i>, in all cases these ARG values are <b>not</b> <br/> automatically populated. You must always declare them within each <b>FROM</b> section <br/> of the <b>Containerfile</b>.</p>

<p>The available <b>ARG &lt;name&gt;</b> variables are available with two prefixes:</p>
<dl> 
<dt>•</dt> 
<dd><b>TARGET...</b> variable names represent details about the currently running build context (i.e. &quot;inside&quot; the container). These are often the most useful:</dd>
</dl> <ul> <li><b>TARGETOS</b>: For example <b>linux</b></li> <li><b>TARGETARCH</b>: For example <b>amd64</b></li> <li><b>TARGETPLATFORM</b>: For example <b>linux/amd64</b></li> <li><b>TARGETVARIANT</b>: Uncommonly used, specific to <b>TARGETARCH</b></li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>BUILD...</b> variable names signify details about the <i>host</i> performing the build (i.e. &quot;outside&quot; the container):</dd>
</dl> <ul> <li><b>BUILDOS</b>: OS of host performing the build</li> <li><b>BUILDARCH</b>: Arch of host performing the build</li> <li><b>BUILDPLATFORM</b>: Combined OS/Arch of host performing the build</li> <li><b>BUILDVARIANT</b>: Uncommonly used, specific to <b>BUILDARCH</b></li>
</ul> 
<p>An example <b>Containerfile</b> that uses <b>TARGETARCH</b> to fetch an arch-specific binary could be:</p>

<pre>  FROM busybox
  ARG TARGETARCH
  RUN curl -sSf -O https://example.com/downloads/bin-${TARGETARCH}.zip
</pre>

<p>Assuming the host platform is <b>linux/amd64</b> and foreign-architecture emulation <br/> enabled (e.g. <b>qemu-user-static</b>), then running the command:</p>

<pre>  $ podman build --platform linux/s390x .
</pre>

<p>Would end up running <b>curl</b> on <b>https://example.com/downloads/bin-s390x.zip</b> and producing <br/> a container image suited for the the <b>linux/s390x</b> platform. <b>Note:</b> Emulation isn't <br/> strictly required, these special build-args will also function when building using <br/> <b>podman farm build</b>.</p>

<p><b>ONBUILD</b> <br/> -- <b>ONBUILD [INSTRUCTION]</b> <br/> The <b>ONBUILD</b> instruction adds a trigger instruction to an image. The <br/> trigger is executed at a later time, when the image is used as the base for <br/> another build. Container engines execute the trigger in the context of the downstream <br/> build, as if the trigger existed immediately after the <b>FROM</b> instruction in <br/> the downstream Containerfile.</p>

<p>You can register any build instruction as a trigger. A trigger is useful if <br/> you are defining an image to use as a base for building other images. For <br/> example, if you are defining an application build environment or a daemon that <br/> is customized with a user-specific configuration.</p>

<p>Consider an image intended as a reusable python application builder. It must <br/> add application source code to a particular directory, and might need a build <br/> script called after that. You can't just call <b>ADD</b> and <b>RUN</b> now, because <br/> you don't yet have access to the application source code, and it is different <br/> for each application build.</p>

<p>-- Providing application developers with a boilerplate Containerfile to copy-paste <br/> into their application is inefficient, error-prone, and <br/> difficult to update because it mixes with application-specific code. <br/> The solution is to use <b>ONBUILD</b> to register instructions in advance, to <br/> run later, during the next build stage.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), podman(1), <a href="/docs/linux/man/1-docker/">docker</a>(1)</p>

 <h2>HISTORY</h2>
<pre>May 2014, Compiled by Zac Dover (zdover at redhat dot com) based on docker.com Dockerfile documentation.
Feb 2015, updated by Brian Goff (cpuguy83@gmail.com) for readability
Sept 2015, updated by Sally O'Malley (somalley@redhat.com)
Oct 2016, updated by Addam Hardy (addam.hardy@gmail.com)
Aug 2021, converted Dockerfile man page to Containerfile by Dan Walsh (dwalsh@redhat.com)
</pre>
