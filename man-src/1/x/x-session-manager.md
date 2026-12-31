---

title: "x-session-manager(1)"
name: "x-session-manager"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x-session-manager/"
description: "openbox-session – Runs an Openbox session without any session manager."
---

<p>openbox-session – Runs an Openbox session without any session manager.</p>
 <h2>DESCRIPTION</h2>
<p><b>openbox-session</b> runs an openbox session without any session manager. Without a session manager, you will not be able to save your state from one log in to the next.</p>
<p><b>openbox-session</b> does not take any command line arguments.</p>
<p>On log in, <b>openbox-session</b> will run the ~/.config/openbox/autostart script if it exists, and will run the system-wide script /etc/xdg/openbox/autostart otherwise. You may place anything you want to run automatically in those files, for example:</p>

 
<pre>xsetroot -solid grey &amp; 
gnome-settings-daemon &amp; </pre> <p>Make sure that each line is followed by a &quot;&amp;&quot; or else the script will stop there and further commands will not be executed. You can use the /etc/xdg/openbox/autostart file as an example for creating your own.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-openbox/">openbox</a>(1), <a href="/docs/linux/man/1-openbox-session/">openbox-session</a>(1), <a href="/docs/linux/man/1-openbox-gnome-session/">openbox-gnome-session</a>(1).</p>

<p>The program's full documentation is available on the website: <b>http://openbox.org/</b></p>
<p>Please report bugs to: <b>http://bugzilla.icculus.org/</b> <b></b></p>
