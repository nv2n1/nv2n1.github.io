---
title: "sysrepoctl(1)"
name: "sysrepoctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sysrepoctl/"
description: "sysrepoctl – sysrepo YANG schema manipulation tool"
---

<p>sysrepoctl – sysrepo YANG schema manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>sysrepoctl OPERATION [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>sysrepoctl</b> is a command-line tool for manipulation of YANG schemas in sysrepo. It can list the currently installed schemas and add, remove, or modify them.</p> <h2>OPERATION</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage help.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print only information about sysrepo version.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List YANG modules in sysrepo.</dd> 
<dt><b>-i, --install <i>PATH</i></b></dt> 
<dd>Install the specified schema into sysrepo. Can be in either YANG or YIN format. Can be specified multiple times to install several modules. All the options will affect the module of the last operation and can be specified for each.</dd> 
<dt><b>-u, --uninstall <i>MODULE</i></b></dt> 
<dd>Uninstall the specified module from sysrepo. Can be specified multiple times to uninstall several modules.</dd> 
<dt><b>-c, --change <i>MODULE</i></b></dt> 
<dd>Change access rights, features, or replay support of the specified module. Use special <i>:ALL</i> module name to change the access rights or replay support of all the modules.</dd> 
<dt><b>-U, --update <i>PATH</i></b></dt> 
<dd>Update the specified schema in sysrepo. Can be in either YANG or YIN format. Can be specified multiple times to update several modules.</dd> 
<dt><b>-L, --plugin-list</b></dt> 
<dd>List loaded sysrepo plugins.</dd> 
<dt><b>-P, --plugin-install <i>PATH</i></b></dt> 
<dd>Install a datastore or notification sysrepo plugin. The plugin is simply copied to the designated plugin directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --search-dirs <i>DIR-PATH</i> [:<i>DIR-PATH</i><i>...]</i></b></dt> 
<dd>Directories to search for include/import modules. Directory with already-installed modules is always searched. Accepted by <b>install</b>, <b>update</b> op.</dd> 
<dt><b>-e, --enable-feature <i>FEATURE</i></b></dt> 
<dd>Enabled specific feature or use '*' for all the features. Can be specified multiple times. Accepted by <b>install</b>, <b>change</b> op.</dd> 
<dt><b>-d, --disable-feature <i>FEATURE</i></b></dt> 
<dd>Disable specific feature. Can be specified multiple times. Accepted by <b>change</b> op.</dd> 
<dt><b>-r, --replay <i>STATE</i></b></dt> 
<dd>Change replay support (storing notifications) for this module. Accepted by <b>change</b> op. <i>STATE</i> can be: <br/> • <b>on</b>/<b>1</b> <br/> • <b>off</b>/<b>0</b></dd> 
<dt><b>-o, --owner <i>USER</i></b></dt> 
<dd>Set filesystem owner of a module. Accepted by <b>change</b>, <b>install</b>, <b>update</b> op.</dd> 
<dt><b>-g, --group <i>GROUP</i></b></dt> 
<dd>Set filesystem group of a module. Accepted by <b>change</b>, <b>install</b>, <b>update</b> op.</dd> 
<dt><b>-p, --permissions <i>PERMISSIONS</i></b></dt> 
<dd>Set filesystem permissions of a module (chmod format). Accepted by <b>change</b>, <b>install</b>, <b>update</b> op.</dd> 
<dt><b>-D, --datastore <i>MOD-DATASTORE</i></b></dt> 
<dd>Apply operation to a module datastore. Accepted by <b>change</b> op if <i>permissions</i> are being changed. <i>MOD-DATASTORE</i> can be: <br/> • <b>startup</b> <br/> • <b>running</b> <br/> • <b>candidate</b> <br/> • <b>operational</b> <br/> • <b>notification</b> <br/> • <b>:ALL</b> (default)</dd> 
<dt><b>-m, --module-plugin <i>MOD-DATASTORE</i>:<i>PLUGIN-NAME</i></b></dt> 
<dd>Set specific module datastore plugin for a module datastore. Can be specified multiple times for different module datastores. If <i>PLUGIN-NAME</i> is an empty string, it is set to NULL, which disables the datastore (<b>running</b> datastore only). Unspecified datastores use the default datastore plugins. Accepted by <b>install</b> op.</dd> 
<dt><b>-I, --init-data <i>PATH</i></b></dt> 
<dd>Initial data in a file with XML or JSON extension to be set for a module, useful when there are mandatory top-level nodes. Accepted by <b>install</b> op.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force the specific operation if possible. Accepted by <b>uninstall</b> op.</dd> 
<dt><b>-v, --verbosity <i>LEVEL</i></b></dt> 
<dd>Change verbosity to a level. Accepted by <b>all</b> op. <i>LEVEL</i> can be a string or a number: <br/> • <b>none</b>/<b>0</b> <br/> • <b>error</b>/<b>1</b> (default) <br/> • <b>warning</b>/<b>2</b> <br/> • <b>info</b>/<b>3</b> <br/> • <b>debug</b>/<b>4</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>https://www.sysrepo.org (sysrepo home page)</p>
<dl> 
<dt>https://github.com/sysrepo/sysrepo (sysrepo Git repository)</dt> 

</dl> <h2>AUTHORS</h2>
<p>Michal Vasko &lt;mvasko@cesnet.cz&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 CESNET, a.l.e.</p>
<dl> 
<dt>Copyright © 2018-2022 Deutsche Telekom AG.</dt> 

</dl>
