---

title: "fusioninventory-injector(1)"
name: "fusioninventory-injector"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-injector/"
description: "fusioninventory-injector – A tool to push inventory in an OCS Inventory or compatible server."
---

<p>fusioninventory-injector – A tool to push inventory in an OCS Inventory or compatible server.</p> <h2>SYNOPSIS</h2>
<p>fusioninventory-injector [options] [--file &lt;file&gt;|--directory &lt;directory&gt;|--stdin|--useragent &lt;user-agent&gt;]</p><pre><code>  Options:
    -h --help      this menu
    -d --directory load every .ocs files from a directory
    -R --recursive recursively load .ocs files from &lt;directory&gt;
    -f --file      load a specific file
    -u --url       server URL
    -r --remove    remove succesfuly injected files
    -v --verbose   verbose mode
    --stdin        read data from STDIN
    --useragent    set used HTTP User-Agent for POST
    -x --xml-ua    use Client version found in XML as User-Agent for POST
    --no-ssl-check do not check server SSL certificate
    -C --no-compression don't compress sent XML inventories
  Examples:
    fusioninventory-injector -v -f /tmp/toto-2010-09-10-11-42-22.ocs --url https://login:pw@example/plugins/fusioninventory/
    fusioninventory-injector -v -R -d /srv/ftp/fusion --url https://login:pw@example/plugins/fusioninventory/</code></pre><h2>DESCRIPTION</h2>
<p>This tool can be used to test your server, do benchmark or push inventory from off-line machine.</p>
