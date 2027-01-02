---
title: "distrobox-export(1)"
name: "distrobox-export"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-export/"
description: "distrobox-export – Application and binary exporting"
---

<dl> 
 
<dd> <pre>distrobox-export
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Application and binary exporting</b></p>
<p>distrobox-export takes care of exporting an app or a binary from the container to the host.</p>
<p>The exported app will be easily available in your normal launcher and it will automatically be launched from the container it is exported from.</p> <h2>SYNOPSIS</h2>
<p>distrobox-export</p><dl> 
 
<dd> <pre>--app/-a:       name of the application to export or absolute path to desktopfile to export
--bin/-b:       absolute path of the binary to export
--list-apps:        list applications exported from this container
--list-binaries     list binaries exported from this container, use -ep to specify custom paths to search
--delete/-d:        delete exported application or binary
--export-label/-el: label to add to exported application name.
            Use &quot;none&quot; to disable.
            Defaults to (on \$container_name)
--export-path/-ep:  path where to export the binary
--extra-flags/-ef:  extra flags to add to the command
--enter-flags/-nf:  flags to add to distrobox-enter
--sudo/-S:      specify if the exported item should be run as sudo
--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><p>You may want to install graphical applications or CLI tools in your distrobox. Using distrobox-export from inside the container will let you use them from the host itself.</p><h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-export --app mpv [--extra-flags &quot;flags&quot;] [--delete] [--sudo]
distrobox-export --bin /path/to/bin [--export-path ~/.local/bin] [--extra-flags &quot;flags&quot;] [--delete] [--sudo]
    </pre> </dd>
</dl>
<p><b>App export example</b></p>
<dl> 
 
<dd> <pre>distrobox-export --app abiword
    </pre> </dd>
</dl>
<p>This tool will simply copy the original .desktop files along with needed icons, add the prefix /usr/local/bin/distrobox-enter -n distrobox_name -e ... to the commands to run, and save them in your home to be used directly from the host as a normal app.</p>
<dl> 
 
<dd> <pre>distrobox-export --app /opt/application/my-app.desktop
    </pre> </dd>
</dl>
<p>This will skip searching for the desktopfile in canonical paths, and just use the provided file path.</p>
<p><b>Binary export example</b></p>
<dl> 
 
<dd> <pre>distrobox-export --bin /usr/bin/code --extra-flags &quot;--foreground&quot; --export-path $HOME/.local/bin
    </pre> </dd>
</dl>
<p>In the case of exporting binaries, you will have to specify <b>where</b> to export it (--export-path) and the tool will create a little wrapper script that will distrobox-enter -e from the host, the desired binary. This can be handy with the use of direnv to have different versions of the same binary based on your env or project.</p>
<p>The exported binaries will be exported in the “–export-path” of choice as a wrapper script that acts naturally both on the host and in the container.</p>
<p><b>Additional flags</b></p>
<p>You can specify additional flags to add to the command, for example if you want to export an electron app, you could add the “–foreground” flag to the command:</p>
<dl> 
 
<dd> <pre>distrobox-export --app atom --extra-flags &quot;--foreground&quot;
distrobox-export --bin /usr/bin/vim --export-path ~/.local/bin --extra-flags &quot;-p&quot;
    </pre> </dd>
</dl>
<p>This works for binaries and apps. Extra flags are only used then the exported app or binary is used from the host, using them inside the container will not include them.</p>
<p><b>Unexport</b></p>
<p>The option “–delete” will un-export an app or binary</p>
<dl> 
 
<dd> <pre>distrobox-export --app atom --delete
distrobox-export --bin /usr/bin/vim --export-path ~/.local/bin --delete
    </pre> </dd>
</dl>
<p><b>Run as root in the container</b></p>
<p>The option “–sudo” will launch the exported item as root inside the distrobox.</p>
<p><b>Notes</b></p>
<p>Note you can use –app OR –bin but not together. [IMAGE: <a href="https://user-images.githubusercontent.com/598882/144294795-c7785620-bf68-4d1b-b251-1e1f0a32a08d.png">app-export</a>] app-export</p>
<p>NOTE: some electron apps such as vscode and atom need additional flags to work from inside the container, use the --extra-flags option to provide a series of flags, for example:</p>
<p>distrobox-export --app atom --extra-flags &quot;--foreground&quot;</p>
