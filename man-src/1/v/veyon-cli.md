---
title: "veyon-cli(1)"
name: "veyon-cli"
section: "1"
letter: "v"
url: "/docs/linux/man/1-veyon-cli/"
description: "veyon-cli – Veyon Command Line Interface"
---

<p>veyon-cli – Veyon Command Line Interface</p> <h2>SYNOPSIS</h2>
<p>veyon-cli help</p><p>veyon-cli &lt;module&gt; help</p><p>veyon-cli &lt;module&gt; help &lt;command&gt;</p><p>veyon-cli &lt;module&gt; &lt;command&gt; [parameters]</p><h2>DESCRIPTION</h2>
<p><b>VEYON-CLI</b> is a command line tool that in addition to the Veyon Configurator allows various configuration adjustments, automated tasks and the use of some Veyon functions without graphical interaction. The program is run either interactively on the command line or script controlled with usually elevated privileges.</p>
<p>For administrative tasks, the Veyon Configurator and the command line tool Veyon Control are available. Veyon Control can be started via the command <b>veyon-cli</b> in the command line. If the Veyon installation directory is not in the $PATH environment variable, you must first change to the installation directory or prepend the directory to the program name.</p>
<p>Veyon Control falls into various control modules. For each module a set of commands is available.</p>
<p>Available modules are:</p>

<dl> 
<dt><i>authkeys</i></dt> 
<dd>Commands for managing authentication keys  </dd> 
<dt><i>config</i></dt> 
<dd>Commands for managing the configuration of Veyon  </dd> 
<dt><i>ldap</i></dt> 
<dd>Commands for configuring and testing LDAP/AD integration  </dd> 
<dt><i>networkobjects</i></dt> 
<dd>Commands for managing the builtin network object directory  </dd> 
<dt><i>remoteaccess</i></dt> 
<dd>Remote view or control a computer  </dd> 
<dt><i>service</i></dt> 
<dd>Commands for configuring and controlling Veyon Service  </dd> 
<dt><i>shell</i></dt> 
<dd>Commands for shell functionalities <p>If the <b>veyon-cli</b> command is called with the <i>help</i> parameter, a list of all available modules is displayed. The list can vary depending on the installed Veyon plugins.</p> <p>Each module supports the <i>help</i> command, so that a list of all available commands can be displayed for each module.</p>  </dd>
</dl> <h2>AUTHKEYS MODULE</h2>
<p>The authkeys module allows the management of authentication keys so that common operations such as importing an authentication key or assigning a user group can be easily automated.</p>

<dl> 
<dt><i>create &lt;NAME&gt;</i></dt> 
<dd>This command creates a new pair of authentication keys and stores the private and public keys in the configured key directory. The parameter must be a name for the key, which may only contain letters.  </dd> 
<dt><i>delete &lt;KEY&gt;</i></dt> 
<dd>This command deletes the &lt;KEY&gt; authentication key from the configured key directory. Please note that a key cannot be recovered once it has been deleted.  </dd> 
<dt><i>export &lt;KEY&gt; [&lt;FILE&gt;]</i></dt> 
<dd>This command exports the &lt;KEY&gt; to &lt;FILE&gt; authentication key. If &lt;FILE&gt; is not specified, the file name is derived from the name and type of &lt;KEY&gt;.</dd> 
<dt><i>extract &lt;KEY&gt;</i></dt> 
<dd>This command extracts the public key part from the private key &lt;KEY&gt; and saves it as the associated public key. When setting up another master computer, it is therefore sufficient to transfer the private key. The public key can then be extracted.</dd> 
<dt><i>import &lt;KEY&gt; [&lt;FILE&gt;]</i></dt> 
<dd>This command imports the authentication key &lt;KEY&gt; from &lt;FILE&gt;. If &lt;FILE&gt; is not specified, the file name is derived from the name and type of &lt;KEY&gt;.</dd> 
<dt><i>list [details]</i></dt> 
<dd>This command lists all available authentication keys in the configured key directory. If the details option is specified, a table with key details is output instead. Some details may be missing if a key cannot be accessed, e.g. due to missing read permissions.</dd> 
<dt><i>setaccessgroup &lt;KEY&gt; &lt;ACCESS GROUP&gt;</i></dt> 
<dd>This command adjusts the file access permissions on the &lt;KEY&gt; so that only the user group &lt;ACCESS GROUP&gt; has read access to it.  </dd>
</dl> <h2>CONFIG MODULE</h2>
<p>Available commands for the config module are:</p>

<dl> 
<dt><i>clear</i></dt> 
<dd>Clear system-wide Veyon configuration. This command resets the entire local configuration by deleting all configuration keys. Use this command to recreate a defined state before importing another configuration: <p> <br/> <b>veyon-cli</b> config clear</p>  </dd> 
<dt><i>export</i></dt> 
<dd>Export configuration to given file.This command exports the local configuration to a file. The name of the destination file must be specified as an additional parameter: <p> <br/> <b>veyon-cli</b> config export myconfig.json</p>  </dd> 
<dt><i>get</i></dt> 
<dd>Read and output configuration value for given key. This command allows reading a single configuration key. The name of the key must be supplied as a parameter. <p> <br/> <b>veyon-cli</b> config get Network/PrimaryServicePort</p>  </dd> 
<dt><i>import</i></dt> 
<dd>Import configuration from given file. This command imports a previously exported configuration file into the local configuration. The name of the configuration file to be imported must be specified as an additional argument: <p> <br/> <b>veyon-cli</b> config import myconfig.json</p>  </dd> 
<dt><i>list</i></dt> 
<dd>List all configuration keys and values. This command shows a list of all configuration keys and their corresponding values. <p> <br/> <b>veyon-cli</b> config list</p> <p>Using this command you can find the names of configuration keys in order to get oder set them one by one.</p>  </dd> 
<dt><i>set</i></dt> 
<dd>Write given value to given configuration key. With this command a single configuration key can be written. The name of the key and the desired value must be passed as additional arguments: <p> <br/> <b>veyon-cli</b> config set Network/PrimaryServicePort 12345</p> <p> <br/> <b>veyon-cli</b> config set Service/Autostart true</p> <p> <br/> <b>veyon-cli</b> config set UI/Language de_DE</p>  </dd> 
<dt><i>unset</i></dt> 
<dd>Unset (remove) given configuration key. This command deletes a single configuration key resulting in Veyon using the internal index:`default value for this key. The name of the key must be passed as an additional argument: <p> <br/> <b>veyon-cli</b> config unset Directories/Screenshots</p>  </dd> 
<dt><i>upgrade</i></dt> 
<dd>Upgrade and save configuration of program and plugins. With this command the configuration of Veyon and all plugins can be updated and saved. This may be necessary if settings or configuration formats have changed due to program or plugin updates.  </dd>
</dl> <h2>LDAP MODULE</h2>
<p>There are several LDAP specific operations provided through Veyon Control All operations are provided through the LDAP module. All lists of all supported commands is printed on entering</p>
<p> <br/> <b>veyon-cli</b> ldap help</p>
<p>whereas command specific help texts can be shown via</p>
<p> <br/> <b>veyon-cli</b> ldap help &lt;command&gt;</p>
<p>The available commands are:</p>

<dl> 
<dt><i>autoconfigurebasedn</i></dt> 
<dd>This command can be used to automatically determine the used Base DN and permanently write it to the configuration. An LDAP server URL and optionally a naming context attribute have to be supplied as parameters: <p> <br/> <b>veyon-cli</b> ldap autoconfigurebasedn ldap://192.168.1.2/ namingContexts</p> <p> <br/> <b>veyon-cli</b> ldap autoconfigurebasedn ldap://Administrator:MYPASSWORD@192.168.1.2:389/</p>  </dd> 
<dt><i>query</i></dt> 
<dd>This command allows querying LDAP objects (rooms, computers, groups, users) and is designed mainly for debugging purposes. However, the function can also be used for developing scripts that may be helpful for system integration. <p> <br/> <b>veyon-cli</b> ldap query users</p> <p> <br/> <b>veyon-cli</b> ldap query computers</p>  </dd>
</dl> <h2>NETWORKOBJECTS MODULE</h2>
<p>Veyon provides a built-in network object directory that can be used when no LDAP server is available. This network object directory can be managed in the Veyon Configurator as well as on the command line. Certain operations such as CSV import are currently only available on the command line. For most commands, a detailed description with examples is available in the command-specific help. The following commands can be used in the NETWORKOBJECTS module:</p>

<dl> 
<dt><i>add &lt;TYPE&gt; &lt;NAME&gt; [&lt;HOST ADDRESS&gt; &lt;MAC ADDRESS&gt; &lt;PARENT&gt;]</i></dt> 
<dd>This command adds an object, where &lt;TYPE&gt; can be room or computer. &lt;PARENT&gt; can be specified as name or UUID.  </dd> 
<dt><i>clear</i></dt> 
<dd>This command resets the entire network object directory, i.e. all rooms and computers are removed. This operation is particularly useful before any automated import.  </dd> 
<dt><i>dump</i></dt> 
<dd>This command outputs the complete network object directory as a flat table. Each property such as object UID, type or name is displayed as a separate column.  </dd> 
<dt><i>export &lt;FILE&gt; [room &lt;ROOM&gt;] [format &lt;FORMAT-STRING-WITH-VARIABLES&gt;]</i></dt> 
<dd>This command can be used to export either the complete network object dictionary or only the specified room to a text file. The formatting can be controlled via a format string and the variables it contains, so that, for example, a CSV file can be generated. Valid variables are %type%, %name%, %host%, %mac% and %room%. Various examples are given in the command help (<b>veyon-cli</b> networkobjects help export).  </dd> 
<dt><i>import &lt;FILE&gt; [room &lt; SPACE&gt;] [format &lt;FORMAT-STRING-WITH-VARIABLES&gt;] [regex &lt;REGULAR-EXPRESSION-WITH-VARIABLES&gt;]</i></dt> 
<dd>This command can be used to import a text file into the network object directory. The processing of the input data can be controlled via a format string or a regular expression and contained variables. This way both CSV files and otherwise structured data can be imported. Valid variables are %name%, %host%, %mac% and %room%. Various examples are given in the command help (<b>veyon-cli</b> networkobjects help import).  </dd> 
<dt><i>list</i></dt> 
<dd>This command prints the complete network object directory as a formatted list. Unlike the dump command, the hierarchy of rooms and computers is represented by appropriate formatting.  </dd> 
<dt><i>remove &lt;OBJECT&gt;</i></dt> 
<dd>This command removes the specified object from the directory. &lt;OBJECT&gt; can be specified as name or UUID. When a room is removed, all computers in it are also removed.  </dd>
</dl> <h2>REMOTEACCESS MODULE</h2>
<p>The remoteaccess module provides functions for a graphical remote access to computers. These are the same function that can be accessed from the Veyon Master. For example, the function provided by the command line tool can be used to create a program shortcut for direct access to a particular computer.</p>

<dl> 
<dt><i>control</i></dt> 
<dd>This command opens a window with the remote control function that can be used to control a remote computer. The computer name or IP address (and optionally the TCP port) must be passed as an argument: <p> <br/> <b>veyon-cli</b> remoteaccess control 192.168.1.2</p> </dd> 
<dt><i>view</i></dt> 
<dd>This command opens a window with the remote view function to monitor a remote computer. In this mode the screen content is displayed in real time, but interaction with the computer is not possible until the corresponding button on the tool bar has been clicked. The computer or IP address (and optionally the TCP port) has to be passed as an argument: <p> <br/> <b>veyon-cli</b> remoteaccess view pc5:5900</p>  </dd>
</dl> <h2>SERVICE MODULE</h2>
<p>The local Veyon Service can be controlled using the service module.</p>

<dl> 
<dt><i>register</i></dt> 
<dd>This command registers the Veyon Service in the operating system as a service so that it starts automatically when the computer starts up. <p> <br/> <b>veyon-cli</b> service register</p> </dd> 
<dt><i>unregister</i></dt> 
<dd>This command removes the service registration in the operating system so that the Veyon Service will not start automatically on startup. <p> <br/> <b>veyon-cli</b> service unregister</p> </dd> 
<dt><i>start</i></dt> 
<dd>This command starts the Veyon Service. <p> <br/> <b>veyon-cli</b> service start</p> </dd> 
<dt><i>stop</i></dt> 
<dd>This command stops the Veyon Service. <p> <br/> <b>veyon-cli</b> service stop</p> </dd> 
<dt><i>restart</i></dt> 
<dd>This command restarts the Veyon Service. <p> <br/> <b>veyon-cli</b> service restart</p> </dd> 
<dt><i>status</i></dt> 
<dd>This command queries and displays the status of the Veyon Service. <p> <br/> <b>veyon-cli</b> service status</p>  </dd>
</dl> <h2>SHELL MODULE</h2>
<p>Simple shell functionalities are provided by the shell module. If this module is called without further arguments, an interactive mode is started. In this mode, all CLI commands can be entered direcliy without having to specify and call the <b>veyon-cli</b> program for each command. The mode can be exited by entering the keyword exit.</p>
<p>Additionally the module can be used for automated processing of commands in a text file in order to implement simple batch processing:</p>

<dl> 
<dt><i>run &lt;FILE&gt;</i></dt> 
<dd>This command executes the commands specified in the text file line by line. Operations are executed independently of the result of previous operations, i.e. an error does not lead to termination.  </dd>
</dl> <h2>FURTHER INFORMATION</h2>
<p>For more information about the <b></b><b>veyon-cli</b> command, point your browser to file:///usr/share/doc/veyon-cli/ or https://veyon.io/.</p>
 <h2>SEE ALSO</h2>
<p>veyon-service(1), veyon-master(1), veyon-configurator(1)</p>

<p>https://veyon.io/</p>
 <h2>AUTHOR</h2>
<p>Veyon has been written by Tobias Junghans.</p>
<p>This manual page has been written by Tobias Junghans and Mike Gabriel.</p>
