---
title: "deb2docker(1)"
name: "deb2docker"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb2docker/"
description: "deb2docker – Build a Docker image with given Debian packages"
---

<p><b>deb2docker</b> - Build a Docker image with given Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>deb2docker [-hB][-c CMD][-f FROM][-n NAME][-o DIR][-p PRE_SCRIPT][-s POST_SCRIPT] packages</code></pre><h2>DESCRIPTION</h2>
<p><b>deb2docker</b> is a simple script which takes as input a list of Debian packages and generates automatically a Docker container including these packages. A set of <i>freedesktop.org</i> desktop launchers are also generated based on the .desktop and icon files found in the packages. In addition, a desktop launcher is created to start the container in a Terminal.</p>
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
<dd>DIR/Dockerfile</dd> 
<dt>•</dt> 
<dd>DIR/launchers/</dd> 
<dt>•</dt> 
<dd>DIR/icons/</dd> 
<dt>•</dt> 
<dd>DIR/build</dd> 
<dt>•</dt> 
<dd>DIR/start</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>You need of course to have Docker installed and be part of the <i>docker</i> group:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>sudo apt install docker.io</dd> 
<dt>•</dt> 
<dd>sudo usermod -aG docker $USER`</dd>
</dl>
<p>You may have to manually configure Docker to pass a proxy configuration.</p>
<p>Usual commands typically used to handle Docker containers are:</p>
<dl> 
<dt><b>build</b></dt> 
<dd>docker build –rm Dockerfile <b>run</b> docker run –rm -it NAME <b>clean</b> docker rmi NAME <b>clean ALL</b> docker system prune -a</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Create a Docker container with package <i>x11-apps</i> in directory <i>/tmp/xeyes</i>, and launch <i>xeyes</i>:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>deb2docker -o /tmp/xeyes x11-apps</dd> 
<dt>•</dt> 
<dd>/tmp/xeyes/start xeyes</dd>
</dl> <p>A Desktop launcher is created as /tmp/xeyes/launchers/x11-apps-terminal.desktop</p> <dl> 
<dt>Create a Docker container with <i>x11-apps</i> and <i>meshlab</i></dt> 
<dd>deb2docker x11-apps meshlab</dd> 
<dt>Create a Docker container making sure software channels are active:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>echo “sed -i `s/main/main contrib non-free/g' /etc/apt/sources.list” &gt; pre.sh</dd> 
<dt>•</dt> 
<dd>deb2docker -p pre.sh x11-apps</dd>
</dl> <h2>AUTHORS</h2>
<p>Emmanuel Farhi (emmanuel.farhi@synchrotron-soleil.fr)</p> <h2>SEE ALSO</h2>
<p>deb2apptainer(1), distrobox-create(1), distrobox-enter(1), <a href="/docs/linux/man/1-docker/">docker</a>(1), apptainer(1)</p> <h2>AUTHORS</h2>
<p>Emmanuel Farhi.</p>
