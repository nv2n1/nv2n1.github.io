---
title: "deb2singularity(1)"
name: "deb2singularity"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb2singularity/"
description: "deb2apptainer – Build a Singularity/Apptainer image with given Debian packages"
---

<p><b>deb2apptainer</b> - Build a Singularity/Apptainer image with given Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>deb2apptainer [-hB][-c CMD] [-f FROM][-n NAME] [-o DIR][-p PRE_SCRIPT] [-s POST_SCRIPT] packages
deb2singularity [-hB][-c CMD] [-f FROM][-n NAME] [-o DIR][-p PRE_SCRIPT] [-s POST_SCRIPT] packages</code></pre><h2>DESCRIPTION</h2>
<p><b>deb2apptainer</b> is a simple script which takes as input a list of Debian packages and generates automatically a Singularity/Apptainer container including these packages. A set of <i>freedesktop.org</i> desktop launchers are also generated based on the .desktop and icon files found in the packages. In addition, a desktop launcher is created to start the container in a Terminal.</p>
<p>This tool is suited for deploying applications as containers, as well as for testing Debian packages in a sandbox.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-B</b></dt> 
<dd>do NOT build the image (default is to build). A <i>build</i> script is generated in the DIR target directory.</dd> 
<dt><b>-c EXEC</b></dt> 
<dd>Command to run in the container (default to <i>/bin/bash</i>).</dd> 
<dt><b>-f FROM</b></dt> 
<dd>Distribution is to be used (default to <i>debian:stable</i>).</dd> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-n NAME</b></dt> 
<dd>Name of the image (default is built from the package list).</dd> 
<dt><b>-o DIR</b></dt> 
<dd>Use given directory DIR for the build (default is in /tmp).</dd> 
<dt><b>-p PRE_SCRIPT</b></dt> 
<dd>Execute the given script <i>PRE_SCRIPT</i> before packages install.</dd> 
<dt><b>-s POST_SCRIPT</b></dt> 
<dd>Execute the given script <i>POST_SCRIPT</i> after packages install.</dd> 
<dt><b>packages</b></dt> 
<dd>The package list can be any Debian package, as well as local .deb files.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd>DIR/README</dd> 
<dt>•</dt> 
<dd>DIR/image.def</dd> 
<dt>•</dt> 
<dd>DIR/image.sif</dd> 
<dt>•</dt> 
<dd>DIR/launchers/</dd> 
<dt>•</dt> 
<dd>DIR/icons/</dd> 
<dt>•</dt> 
<dd>DIR/build</dd> 
<dt>•</dt> 
<dd>DIR/start</dd>
</dl> <h2>NOTES</h2>
<p>You obviously require to have <i>apptainer</i> installed.</p>
<p>Get the Debian package at: - https://apptainer.org/docs/admin/main/installation.html#install-debian-packages</p>
<p>Usual commands typically used to handle Apptainer/Singularity containers are:</p>
<dl> 
<dt><b>build</b></dt> 
<dd>apptainer build image.sif</dd> 
<dt><b>run</b></dt> 
<dd>apptainer run image.sif apptainer run –nv image.sif # with NVIDIA GPU pass-through</dd> 
<dt><b>info</b></dt> 
<dd>apptainer inspect image.sif</dd> 
<dt><b>header</b></dt> 
<dd>apptainer sif header image.sif</dd> 
<dt><b>data</b></dt> 
<dd>apptainer sif list image.sif</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Create a Singularity/Apptainer container with package <i>x11-apps</i> in directory <i>/tmp/xeyes</i>, and launch <i>xeyes</i>:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>deb2apptainer -o /tmp/xeyes x11-apps</dd> 
<dt>•</dt> 
<dd>/tmp/xeyes/start xeyes</dd>
</dl> <p>A Desktop launcher is created as /tmp/xeyes/launchers/x11-apps-terminal.desktop</p> <dl> 
<dt>Create a Singularity/Apptainer container with <i>x11-apps</i> and <i>meshlab</i></dt> 
<dd>deb2apptainer x11-apps meshlab</dd> 
<dt>Create a Singularity/Apptainer container making sure software channels are active:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>echo “sed -i `s/main/main contrib non-free/g' /etc/apt/sources.list” &gt; pre.sh</dd> 
<dt>•</dt> 
<dd>deb2apptainer -p pre.sh x11-apps</dd>
</dl>
<dl> 
<dt>Create a Singularity/Apptainer container based on specific Debian version, and make use of the GPU:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>echo “echo `deb http://deb.debian.org/debian bullseye main contrib non-free' &gt;&gt; /etc/apt/sources.list” &gt; pre-script.sh</dd> 
<dt>•</dt> 
<dd>deb2apptainer -n pyhst2 -f debian:bullseye -p pre-script.sh -o /tmp/apptainer-pyhst2/ python3-pyhst2-cuda nvidia-smi nvidia-cuda-toolkit</dd> 
<dt>•</dt> 
<dd>apptainer run –nv /tmp/apptainer-pyhst2/pyhst2.sif nvidia-smi ```</dd>
</dl> <h2>AUTHORS</h2>
<p>Emmanuel Farhi (emmanuel.farhi@synchrotron-soleil.fr)</p> <h2>SEE ALSO</h2>
<p>deb2docker(1), distrobox-create(1), distrobox-enter(1), <a href="/docs/linux/man/1-docker/">docker</a>(1), apptainer(1)</p> <h2>AUTHORS</h2>
<p>Emmanuel Farhi.</p>
