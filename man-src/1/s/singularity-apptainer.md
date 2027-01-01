---
title: "singularity.apptainer(1)"
name: "singularity-apptainer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-singularity-apptainer/"
description: "singularity.apptainer – Singularity containers command line interface"
---

<p>singularity.apptainer – Singularity containers command line interface</p> <h2>DESCRIPTION</h2>
<p>Linux container platform optimized for High Performance Computing (HPC) and Enterprise Performance Computing (EPC)</p> <h3>Usage:</h3>
<dl> 
 
<dd>apptainer [global options...]</dd>
</dl> <h3>Description:</h3>
<dl> 
 
<dd>Apptainer containers provide an application virtualization layer enabling mobility of compute via both application and environment portability. With Apptainer one is capable of building a root file system that runs on any other Linux system where Apptainer is installed.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--build-config</b></dt> 
<dd>use configuration needed for building containers</dd> 
<dt><b>-c</b>, <b>--config</b> string</dt> 
<dd>specify a configuration file (for root or unprivileged installation only) (default &quot;/etc/apptainer/apptainer.conf&quot;)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>print debugging information (highest verbosity)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>help for apptainer</dd> 
<dt><b>--nocolor</b></dt> 
<dd>print without color output (default False)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress normal output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>only print errors</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print additional information</dd> 
<dt><b>--version</b></dt> 
<dd>version for apptainer</dd>
</dl> <h3>Available Commands:</h3>
<dl> 
<dt>build</dt> 
<dd>Build an Apptainer image</dd> 
<dt>cache</dt> 
<dd>Manage the local cache</dd> 
<dt>capability</dt> 
<dd>Manage Linux capabilities for users and groups</dd> 
<dt>checkpoint</dt> 
<dd>Manage container checkpoint state (experimental)</dd> 
<dt>completion</dt> 
<dd>Generate the autocompletion script for the specified shell</dd> 
<dt>config</dt> 
<dd>Manage various apptainer configuration (root user only)</dd> 
<dt>delete</dt> 
<dd>Deletes requested image from the library</dd> 
<dt>exec</dt> 
<dd>Run a command within a container</dd> 
<dt>help</dt> 
<dd>Help about any command</dd> 
<dt>inspect</dt> 
<dd>Show metadata for an image</dd> 
<dt>instance</dt> 
<dd>Manage containers running as services</dd> 
<dt>key</dt> 
<dd>Manage OpenPGP keys</dd> 
<dt>keyserver</dt> 
<dd>Manage apptainer keyservers</dd> 
<dt>oci</dt> 
<dd>Manage OCI containers</dd> 
<dt>overlay</dt> 
<dd>Manage an EXT3 writable overlay image</dd> 
<dt>plugin</dt> 
<dd>Manage Apptainer plugins</dd> 
<dt>pull</dt> 
<dd>Pull an image from a URI</dd> 
<dt>push</dt> 
<dd>Upload image to the provided URI</dd> 
<dt>registry</dt> 
<dd>Manage authentication to OCI/Docker registries</dd> 
<dt>remote</dt> 
<dd>Manage apptainer remote endpoints</dd> 
<dt>run</dt> 
<dd>Run the user-defined default command within a container</dd> 
<dt>run-help</dt> 
<dd>Show the user-defined help for an image</dd> 
<dt>search</dt> 
<dd>Search a Container Library for images</dd> 
<dt>shell</dt> 
<dd>Run a shell within a container</dd> 
<dt>sif</dt> 
<dd>Manipulate Singularity Image Format (SIF) images</dd> 
<dt>sign</dt> 
<dd>Add digital signature(s) to an image</dd> 
<dt>test</dt> 
<dd>Run the user-defined tests within a container</dd> 
<dt>verify</dt> 
<dd>Verify digital signature(s) within an image</dd> 
<dt>version</dt> 
<dd>Show the version for Apptainer</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ apptainer help &lt;command&gt; [&lt;subcommand&gt;] <br/> $ apptainer help build <br/> $ apptainer help instance start</dd>
</dl>
<p>For additional help or support, please visit https://apptainer.org/help/</p>
