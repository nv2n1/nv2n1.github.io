---
title: "jgmenututorial(7)"
name: "jgmenututorial"
section: "7"
letter: "j"
url: "/docs/linux/man/7-jgmenututorial/"
description: "jgmenututorial – A step-by-step tutorial to jgmenu"
---

<p>jgmenututorial – A step-by-step tutorial to jgmenu</p> <h2>INTRODUCTION</h2>
<p>This tutorial aims to explain the usage of jgmenu through a set of lessons.</p> <h2>TABLE OF CONTENTS</h2>
<dl> 
<dt>•</dt> 
<dd>Lesson 1 - Get started</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 2 - Architecture</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 3 - Scripting with jgmenu</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 4 - Descriptions</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 5 - Icons</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 6 - Submenus</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 7 - XDG Application Menus</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 8 - Config Options</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 9 - Apprend/Prepend and Separators</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 10 - CSV generators</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Lesson 11 - Search</dd>
</dl> <h2>Lesson 1 - Get started</h2>
<p>After installing jgmenu, start the menu by running the following command</p>
<dl> 
 
<dd> <pre>jgmenu_run
    </pre> </dd>
</dl>
<p>You should see a Linux/BSD system menu showing installed applications. See lesson 7 for further details.</p>
<p>Create a config file (~/.config/jgmenu/jgmenurc) by running</p>
<dl> 
 
<dd> <pre>jgmenu_run init
    </pre> </dd>
</dl>
<p>Full details of config options are covered in jgmenu(1) (jgmenu.1.html).</p>
<p>By entering the interactive mode and then selecting `t', you can try some pre-defined templates/themes.</p>
<dl> 
 
<dd> <pre>jgmenu_run init -i
    </pre> </dd>
</dl>
<p>There are a small number of configuration options which may need manual intervention in order for jgmenu to display correctly on your system.</p>
<dl> 
<dt><b>position_mode</b></dt> 
<dd>There are several methods for positioning the menu. Try fixed, ipc, center and pointer to see what works best on your system. See jgmenu(1) for full details.</dd>
</dl>

<dl> 
<dt><b>menu_margin_x and menu_margin_y</b></dt> 
<dd>If your are using position_mode=fixed, you may need to set these two variables. Depending on what window manager and panel you use, jgmenu may be able to automatically find a suitable vertical and horizontal position, so try without setting these variables first.</dd>
</dl>

<dl> 
<dt><b>menu_halign and menu_valign</b></dt> 
<dd>Again, depending on your system, you may need to manually specify horizontal and vertical alignment of the menu, but try without first.</dd>
</dl>
 <h2>Lesson 2 - Architecture</h2>
<p>The design of jgmenu is very modular, providing a lot of flexibility in how it is used.</p>
<p>When jgmenu is started, two processes are run to produce the menu.</p>
<dl> 
 
<dd> <pre>┌────────────────┐
│ csv-generator  │
└────────────────┘
        |
        V
┌────────────────┐
│ graphical menu │
└────────────────┘
    </pre> </dd>
</dl>
<p>The first process (csv-generator) produces the menu content, whereas the second generates the graphical menu.</p>
<p>jgmenu_run(1) (jgmenu_run.1.html) is a multi-purpose wrapper script which does the following is pseudo code:</p>
<dl> 
 
<dd> <pre>if (jgmenu is already running)
        show menu
else
        start a new instance of jgmenu
    </pre> </dd>
</dl>
<p>This makes it suitable for using with panels and keyboard shortcuts.</p> <h2>Lesson 3 - Scripting with jgmenu</h2>
<p>From this point onwards, it is assumed that you understand basic shell usage including re-direction (e.g. &lt;, &gt;) and piping (e.g. |).</p>
<p>The syntax below (here-document) is used to denote the creation of a text file from whatever is between the EOFs. You can of course use your favourite text editor instead.</p>
<dl> 
 
<dd> <pre>cat &gt;file &lt;&lt;EOF
foo
bar
EOF
    </pre> </dd>
</dl>
<p>There are many ways to run jgmenu. In lesson 1, you saw jgmenu as a long-running application. As we go through the next few lessons we will run jgmenu as a short-lived applications. This means that it starts from scratch every time it is called.</p>
<p>So let's get back to basics. Try the following:</p>
<dl> 
 
<dd> <pre>echo &gt;foo.txt &lt;&lt;EOF
xterm
firefox
EOF
    </pre> </dd>
</dl>
<p>If you have not got used to the here-document syntax yet, it just means that you put the words “xterm” and “firefox” in a text file (which you can of course do using a text editor). Then run either of the following</p>
<dl> 
 
<dd> <pre>cat foo.txt | jgmenu --simple --icon-size=0
jgmenu --vsimple --csv-file=&quot;foo.txt&quot;
    </pre> </dd>
</dl>
<p>The option --simple make jgmenu short-lived and reads menu items from stdin.</p>
<p>The option --icon-size=0, disables icons (i.e. it does not just display them at zero size, it simply does not load them)</p>
<p>The command line argument --vsimple is the same as --simple, but also disables icons and ignores jgmenurc (if it exists).</p>
<p>If you want a menu to be launched by a single script, you could construct it like this:</p>
<dl> 
 
<dd> <pre>cat &lt;&lt;EOF &gt;menu.sh
#!/bin/sh
(
printf &quot;foo\n&quot;
printf &quot;bar\n&quot;
) | jgmenu --vsimple
EOF
chmod +x menu.sh
./menu.sh
    </pre> </dd>
</dl> <h2>Lesson 4 - Descriptions</h2>
<p>As you saw in the previous example, each line fed to stdin becomes a menu item. Any line containing two fields separated by a comma is parsed as description,command. Consider the following CSV menu data:</p>
<dl> 
 
<dd> <pre>Terminal,xterm
File Manager,pcmanfm
    </pre> </dd>
</dl>
<p>This lets you give a more meaningful description to each menu item.</p> <h2>Lesson 5 - Icons</h2>
<p>To display icons, you need to populate the third field. By default, jgmenu will obtain the icon theme from xsettings (if it is running) or tint2rc (if it exists). When running with the –simple argument, make sure that icon_theme is set to something sensible in your $HOME/.config/jgmenu/jgmenurc. Consider the following CSV menu data:</p>
<dl> 
 
<dd> <pre>Browser,        firefox,               firefox
File manager,   pcmanfm,               system-file-manager
Terminal,       xterm,                 utilities-terminal
Lock,           i3lock -c 000000,      system-lock-screen
Exit to prompt, openbox --exit,        system-log-out
Reboot,         systemctl -i reboot,   system-reboot
Poweroff,       systemctl -i poweroff, system-shutdown
    </pre> </dd>
</dl>
<p>In the third field you can also specify the full path if you wish.</p> <h2>Lesson 6 - Submenus</h2>
<p>So far we have looked at producing a single “root” menu only. jgmenu understands a small amount of markup and enables submenus by ^tag() and ^checkout(). Try this:</p>
<dl> 
 
<dd> <pre>Terminal,xterm
File Manager,pcmanfm
Settings,^checkout(settings)
^tag(settings)
Set Background Image,nitrogen
    </pre> </dd>
</dl>
<p>In pseudo-code, build your CSV file as follows:</p>
<dl> 
 
<dd> <pre># the root-menu
item0.0
item0.1
sub1,^checkout(1)
sub2,^checkout(2)
# the first sub-menu
^tag(1)
item1.0
item1.1
# the second sub-menu
^tag(2)
item2.0
item2.1
    </pre> </dd>
</dl>
<p>^root() can be used instead of ^checkout() in order to open the submenu in the parent window.</p> <h2>Lesson 7 - XDG Application Menus</h2>
<p>XDG (freedesktop.org) have defined a Linux/BSD Desktop Menu Specification which is followed by the big Desktop Environments. See menu-spec (http://specifications.freedesktop.org/menu-spec/latest/) for further details. In brief, there are three types of files which define an XDG menu:</p>
<dl> 
<dt><b>.menu</b></dt> 
<dd>XML file describing menu categories and directory structure. Located in /etc/xdg/menus/, or XDG_CONFIG_{HOME,DIRS} equivalent.</dd>
</dl>

<dl> 
<dt><b>.directory</b></dt> 
<dd>Describe menu directories. Located in /usr/share/desktop-directories/, or XDG_DATA_{HOME,DIRS} equivalent.</dd>
</dl>

<dl> 
<dt><b>.desktop</b></dt> 
<dd>Describe applications and contain most of the information needed to build a menu (e.g. Name, Exec command, Icon and Category) Located in /usr/share/applications/, or XDG_DATA_{HOME,DIRS} equivalent.</dd>
</dl>

<p>Most desktop applications provided their own associated .desktop files, whereas .menu and .directory files are supplied by menu packages, such as libmenu-cache (LXDE) and libcargon (XFCE).</p>
<p>The jgmenu core module jgmenu-apps(1) (jgmenu-apps.1.html) provides a system menu based on .desktop files and built-in schema data or a specified schema file, rather than system .menu and .directory files. Whilst this deviates from XDG menu spec, it is much simpler to understand and tweak. It also avoids reliance on menu packages.</p>
<p>For strict XDG compliance, the optional module jgmenu-lx(1) (jgmenu-lx.1.html) can be used.</p>
<p>See Lesson 10 for generic instructions on modules.</p> <h2>Lesson 8 - Config Options</h2>
<p>In lesson 1 we discussed config options position_mode, menu_margin_x, menu_margin_y, menu_halign and menu_valign.</p>
<p>Here follow a few more options you may wish to explore. For full details, see jgmenu(1) (jgmenu.1.html).</p>
<p>Rofi style:</p>
<dl> 
 
<dd> <pre>csv_no_dirs=1
csv_single_window=1
columns=2
menu_width=600
menu_valign=center
menu_halign=center
    </pre> </dd>
</dl>
<p>Synchronize colours, font and icons with tint2 panel</p>
<dl> 
 
<dd> <pre>tint2_look=1
    </pre> </dd>
</dl> <h2>Lesson 9 - Apprend/Prepend and Separators</h2>
<p>When using apps, pmenu or lx, you can add menu items to the top and bottom of the root menu by editing append.csv and/or prepend.csv in ~/.config/jgmenu. For example, try the following:</p>
<p>prepend.csv</p>
<dl> 
 
<dd> <pre>Browser,      firefox,               firefox
File manager, pcmanfm,               system-file-manager
Terminal,     xterm,                 utilities-terminal
^sep()
    </pre> </dd>
</dl>
<p>append.csv</p>
<dl> 
 
<dd> <pre>^sep()
Suspend,      systemctl -i suspend,  system-log-out
Reboot,       systemctl -i reboot,   system-reboot
Poweroff,     systemctl -i poweroff, system-shutdown
    </pre> </dd>
</dl>
<p>In these example we have used the markup ^sep(), which inserts a horizontal separator line. Similarly, ^sep(foo) inserts a text separator displaying “foo”</p> <h2>Lesson 10 - CSV generators</h2>
<p>In previous lessons, we introduced the apps, lx and pmenu. These modules are referred to as “CSV generators” and are invoked as follows:</p>
<dl> 
 
<dd> <pre>jgmenu_run &lt;command&gt;
    </pre> </dd>
</dl>
<p>Built-in “CSV generators” include: apps and ob</p>
<p>Optional “CSV generators” include: lx and pmenu</p>
<p>They are documented by a man page or a simple –help message.</p>
<dl> 
 
<dd> <pre>man jgmenu-&lt;command&gt;
jgmenu_run &lt;command&gt; --help
    </pre> </dd>
</dl>
<p>Here follow some examples of how they can be used.</p>
<p>Specify CSV generator in the config file by setting csv_cmd in ~/.config/jgmenu/jgmenurc</p>
<dl> 
 
<dd> <pre>csv_cmd = pmenu
    </pre> </dd>
</dl>
<p>Specify CSV generator on the command line</p>
<dl> 
 
<dd> <pre>jgmenu --csv-cmd=&quot;jgmenu_run pmenu&quot;
    </pre> </dd>
</dl>
<p>Pipe the CSV output to jgmenu (using --simple to read from stdin)</p>
<dl> 
 
<dd> <pre>jgmenu_run pmenu | jgmenu --simple
    </pre> </dd>
</dl>
<p>Create a pipemenu using ^pipe() markup. Consider this example</p>
<dl> 
 
<dd> <pre>Terminal,xterm
File Manager,pcmanfm
^pipe(jgmenu_run pmenu)
    </pre> </dd>
</dl> <h2>Lesson 11 - Search</h2>
<p>jgmenu has search support, which can be invoked by just typing when the menu is open.</p>
<p>A search box can be inserted using widgets. For example, add this to ~/.config/jgmenu/prepend.csv:</p>
<dl> 
 
<dd> <pre>@search,,3,3,150,20,2,left,top,auto,#000000 0,Type to Search
    </pre> </dd>
</dl>
<p>Make sure you adjust menu padding accordingly, for example</p>
<dl> 
 
<dd> <pre>menu_padding_top=24
    </pre> </dd>
</dl>
<p>A search can also be invoked by associating a widget with a ^filter() command.</p> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
