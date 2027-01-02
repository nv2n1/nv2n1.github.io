---
title: "itango3-qt(1)"
name: "itango3-qt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-itango3-qt/"
description: "itango – itango"
---

<p>itango – itango</p>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; is a PyTango CLI based on IPython &lt;http://ipython.org/&gt;. It is designed to be used as an IPython profile.</p>
<p>It is available since PyTango 7.1.2 and has been moved to a separate project since PyTango 9.2.0.</p>
<p>You can start ITango &lt;https://pypi.python.org/pypi/itango/&gt; by typing on the command line:</p> 
<pre>$ itango
</pre>
<p>or the equivalent:</p> 
<pre>$ ipython --profile=tango
</pre>
<p>and you should get something like this: [image]</p> <h2>FEATURES</h2>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; works like a normal python console, but it gives you in addition a nice set of features from IPython &lt;http://ipython.org/&gt; like:</p> <ul> <li>proper (bash-like) command completion</li> <li>automatic expansion of python variables, functions, types</li> <li>command history (with up/down arrow keys, %hist command)</li> <li>help system ( object? syntax, help(object))</li> <li>persistently store your favorite variables</li> <li>color modes</li>
</ul>
<p>For a complete list checkout the IPython web page &lt;http://ipython.org/&gt;.</p>
<p>Plus an additional set of Tango &lt;http://www.tango-controls.org/&gt; specific features:</p> <ul> <li>automatic import of Tango objects to the console namespace (<i>tango</i> module, <b>DeviceProxy</b> (=Device), <b>Database</b>, <b>Group</b> and <b>AttributeProxy</b> (=Attribute))</li> <li>device name completion</li> <li>attribute name completion</li> <li>automatic tango object member completion</li> <li>list tango devices, classes, servers</li> <li>customized tango error message</li> <li>tango error introspection</li> <li>switch database</li> <li>refresh database</li> <li>list tango devices, classes</li> <li>store favorite tango objects</li> <li>store favorite tango devices</li> <li>tango color modes</li>
</ul>
<p>Check the Highlights to see how to put these feature to good use :-)</p> <h2>HIGHLIGHTS</h2> <h3>Tab completion</h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; exports many tango specific objects to the console namespace. These include:</p> <dl> 
<dt>•</dt> 
<dd>the tango module itself</dd>
</dl> 
<pre>ITango [1]: tango
Result [1]: &lt;module 'tango' from ...&gt;
</pre>
<dl> 
<dt>•</dt> 
<dd>The <b>DeviceProxy</b> (=Device), <b>AttributeProxy</b> (=Attribute), <b>Database</b> and <b>Group</b> classes</dd>
</dl> 
<pre>ITango [1]: De&lt;tab&gt;
DeprecationWarning            Device       DeviceProxy
ITango [2]: Device
Result [2]: &lt;class 'tango._tango.DeviceProxy'&gt;
ITango [3]: Device(&quot;sys/tg_test/1&quot;)
Result [3]: DeviceProxy(sys/tg_test/1)
ITango [4]: Datab&lt;tab&gt;
ITango [4]: Database
ITango [4]: Att&lt;tab&gt;
Attribute       AttributeError  AttributeProxy
</pre>
<dl> 
<dt>•</dt> 
<dd>The Tango <b>Database</b> object to which the itango session is currently connected</dd>
</dl> 
<pre>ITango [1]: db
Result [1]: Database(homer, 10000)
</pre>
<h3>Device name completion</h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; knows the complete list of device names (including alias) for the current tango database. This means that when you try to create a new Device, by pressing &lt;tab&gt; you can see a context sensitive list of devices.</p> 
<pre>ITango [1]: test = Device(&quot;&lt;tab&gt;
Display all 3654 possibilities? (y or n) n
ITango [1]: test = Device(&quot;sys&lt;tab&gt;
sys/access_control/1  sys/database/2        sys/tautest/1         sys/tg_test/1
ITango [2]: test = Device(&quot;sys/tg_test/1&quot;)
</pre>
<h3>Attribute name completion</h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; can inspect the list of attributes in case the device server for the device where the attribute resides is running.</p> 
<pre>ITango [1]: short_scalar = Attribute(&quot;sys&lt;tab&gt;
sys/access_control/1/  sys/database/2/        sys/tautest/1/         sys/tg_test/1/
ITango [1]: short_scalar = Attribute(&quot;sys/tg_test/1/&lt;tab&gt;
sys/tg_test/1/State                sys/tg_test/1/no_value
sys/tg_test/1/Status               sys/tg_test/1/short_image
sys/tg_test/1/ampli                sys/tg_test/1/short_image_ro
sys/tg_test/1/boolean_image        sys/tg_test/1/short_scalar
sys/tg_test/1/boolean_image_ro     sys/tg_test/1/short_scalar_ro
sys/tg_test/1/boolean_scalar       sys/tg_test/1/short_scalar_rww
sys/tg_test/1/boolean_spectrum     sys/tg_test/1/short_scalar_w
sys/tg_test/1/boolean_spectrum_ro  sys/tg_test/1/short_spectrum
sys/tg_test/1/double_image         sys/tg_test/1/short_spectrum_ro
sys/tg_test/1/double_image_ro      sys/tg_test/1/string_image
sys/tg_test/1/double_scalar        sys/tg_test/1/string_image_ro
...
ITango [1]: short_scalar = Attribute(&quot;sys/tg_test/1/short_scalar&quot;)
ITango [29]: print test.read()
DeviceAttribute[
data_format = tango._tango.AttrDataFormat.SCALAR
  dim_x = 1
  dim_y = 0
has_failed = False
is_empty = False
   name = 'short_scalar'
nb_read = 1
nb_written = 1
quality = tango._tango.AttrQuality.ATTR_VALID
r_dimension = AttributeDimension(dim_x = 1, dim_y = 0)
   time = TimeVal(tv_nsec = 0, tv_sec = 1279723723, tv_usec = 905598)
   type = tango._tango.CmdArgType.DevShort
  value = 47
w_dim_x = 1
w_dim_y = 0
w_dimension = AttributeDimension(dim_x = 1, dim_y = 0)
w_value = 0]
</pre>
<h3>Automatic tango object member completion</h3>
<p>When you create a new tango object, (ex.: a device), itango is able to find out dynamically which are the members of this device (including tango commands and attributes if the device is currently running)</p> 
<pre>ITango [1]: test = Device(&quot;sys/tg_test/1&quot;)
ITango [2]: test.&lt;tab&gt;
Display all 240 possibilities? (y or n)
...
test.DevVoid                            test.get_access_control
test.Init                               test.get_asynch_replies
test.State                              test.get_attribute_config
test.Status                             test.get_attribute_config_ex
test.SwitchStates                       test.get_attribute_list
...
ITango [2]: test.short_&lt;tab&gt;
test.short_image        test.short_scalar       test.short_scalar_rww   test.short_spectrum
test.short_image_ro     test.short_scalar_ro    test.short_scalar_w     test.short_spectrum_ro
ITango [2]: test.short_scalar        # old style: test.read_attribute(&quot;short_scalar&quot;).value
Result [2]: 252
ITango [3]: test.Dev&lt;tab&gt;
test.DevBoolean               test.DevUShort                test.DevVarShortArray
test.DevDouble                test.DevVarCharArray          test.DevVarStringArray
test.DevFloat                 test.DevVarDoubleArray        test.DevVarULongArray
test.DevLong                  test.DevVarDoubleStringArray  test.DevVarUShortArray
test.DevShort                 test.DevVarFloatArray         test.DevVoid
test.DevString                test.DevVarLongArray
test.DevULong                 test.DevVarLongStringArray
ITango [3]: test.DevDouble(56.433)  # old style: test.command_inout(&quot;DevDouble&quot;).
Result [3]: 56.433
</pre>
<h3>Tango classes as <b>DeviceProxy</b></h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; exports all known tango classes as python alias to <b>DeviceProxy</b>. This way, if you want to create a device of class which you already know (say, Libera, for example) you can do:</p> 
<pre>ITango [1]: lib01 = Libera(&quot;BO01/DI/BPM-01&quot;)
</pre>
<p>One great advantage is that the tango device name completion is sensitive to the type of device you want to create. This means that if you are in the middle of writing a device name and you press the &lt;tab&gt; key, only devices of the tango class 'Libera' will show up as possible completions.</p> 
<pre>ITango [1]: bpm1 = Libera(&quot;&lt;tab&gt;
BO01/DI/BPM-01  BO01/DI/BPM-09  BO02/DI/BPM-06  BO03/DI/BPM-03  BO03/DI/BPM-11  BO04/DI/BPM-08
BO01/DI/BPM-02  BO01/DI/BPM-10  BO02/DI/BPM-07  BO03/DI/BPM-04  BO04/DI/BPM-01  BO04/DI/BPM-09
BO01/DI/BPM-03  BO01/DI/BPM-11  BO02/DI/BPM-08  BO03/DI/BPM-05  BO04/DI/BPM-02  BO04/DI/BPM-10
BO01/DI/BPM-04  BO02/DI/BPM-01  BO02/DI/BPM-09  BO03/DI/BPM-06  BO04/DI/BPM-03  BO04/DI/BPM-11
BO01/DI/BPM-05  BO02/DI/BPM-02  BO02/DI/BPM-10  BO03/DI/BPM-07  BO04/DI/BPM-04
BO01/DI/BPM-06  BO02/DI/BPM-03  BO02/DI/BPM-11  BO03/DI/BPM-08  BO04/DI/BPM-05
BO01/DI/BPM-07  BO02/DI/BPM-04  BO03/DI/BPM-01  BO03/DI/BPM-09  BO04/DI/BPM-06
BO01/DI/BPM-08  BO02/DI/BPM-05  BO03/DI/BPM-02  BO03/DI/BPM-10  BO04/DI/BPM-07
ITango [1]: bpm1 = Libera(&quot;BO01&lt;tab&gt;
BO01/DI/BPM-01  BO01/DI/BPM-03  BO01/DI/BPM-05  BO01/DI/BPM-07  BO01/DI/BPM-09  BO01/DI/BPM-11
BO01/DI/BPM-02  BO01/DI/BPM-04  BO01/DI/BPM-06  BO01/DI/BPM-08  BO01/DI/BPM-10
ITango [1]: bpm1 = Libera(&quot;BO01/DI/BPM-01&quot;)
</pre>
<h3>Customized device representation</h3>
<p>When you use ipython &gt;= 0.11 with a Qt console frontend:</p> 
<pre>$ itango qtconsole
</pre>
<p>typing a variable containing a tango device object followend by <b>Enter</b> will present you with a customized representation of the object instead of the usual <b>repr()</b> :</p> <p>[image]</p><p>You can customize the icon that itango displays for a specific device. The first thing to do is to copy the image file into <i>itango.resource</i> installation directory (if you don't have permissions to do so, copy the image into a directory of your choosing and make sure it is accessible from itango).</p>
<p>If you want to use the image for all devices of a certain tango class, just add a new tango class property called <i>__icon</i>. You can do it with jive or, of course, with itango itself:</p> 
<pre>db.put_class_property(&quot;Libera&quot;, dict(__icon=&quot;libera.png&quot;))
# if you placed your image in a directory different than itango.resource
# then, instead you have to specify the absolute directory
db.put_class_property(&quot;Libera&quot;, dict(__icon=&quot;/home/homer/.config/itango/libera.png&quot;))
</pre>
<p>If you need different images for different devices of the same class, you can specify an <i>__icon</i> property at the device level (which takes precedence over the class property value, if defined):</p> 
<pre>db.put_device_property(&quot;BO01/DI/BPM-01&quot;, dict(__icon=&quot;libera2.png&quot;))
</pre>
<h3>List tango devices, classes, servers</h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; provides a set of magic functions (ipython lingo) that allow you to check for the list tango devices, classes and servers which are registered in the current database.</p> 
<pre>ITango [1]: lsdev
                                  Device                     Alias                    Server                Class
---------------------------------------- ------------------------- ------------------------- --------------------
              expchan/BL99_Dummy0DCtrl/1                  BL99_0D1                 Pool/BL99      ZeroDExpChannel
                  simulator/bl98/motor08                                      Simulator/BL98            SimuMotor
              expchan/BL99_Dummy0DCtrl/3                  BL99_0D3                 Pool/BL99      ZeroDExpChannel
              expchan/BL99_Dummy0DCtrl/2                  BL99_0D2                 Pool/BL99      ZeroDExpChannel
              expchan/BL99_Dummy0DCtrl/5                  BL99_0D5                 Pool/BL99      ZeroDExpChannel
              expchan/BL99_Dummy0DCtrl/4                  BL99_0D4                 Pool/BL99      ZeroDExpChannel
              expchan/BL99_Dummy0DCtrl/7                  BL99_0D7                 Pool/BL99      ZeroDExpChannel
              expchan/BL99_Dummy0DCtrl/6                  BL99_0D6                 Pool/BL99      ZeroDExpChannel
                  simulator/bl98/motor01                                      Simulator/BL98            SimuMotor
                  simulator/bl98/motor02                                      Simulator/BL98            SimuMotor
                  simulator/bl98/motor03                                      Simulator/BL98            SimuMotor
   mg/BL99/_mg_macserv_26065_-1320158352                                           Pool/BL99           MotorGroup
                  simulator/bl98/motor05                                      Simulator/BL98            SimuMotor
                  simulator/bl98/motor06                                      Simulator/BL98            SimuMotor
                  simulator/bl98/motor07                                      Simulator/BL98            SimuMotor
                simulator/BL98/motctrl01                                      Simulator/BL98        SimuMotorCtrl
              expchan/BL99_Simu0DCtrl1/1                  BL99_0D8                 Pool/BL99      ZeroDExpChannel
             expchan/BL99_UxTimerCtrl1/1                BL99_Timer                 Pool/BL99         CTExpChannel
...
ITango [1]: lsdevclass
SimuCoTiCtrl                   TangoAccessControl             ZeroDExpChannel
Door                           Motor                          DataBase
MotorGroup                     IORegister                     SimuMotorCtrl
TangoTest                      MacroServer                    TauTest
SimuMotor                      SimuCounterEx                  MeasurementGroup
Pool                           CTExpChannel
ITango [1]: lsserv
MacroServer/BL99               MacroServer/BL98               Pool/V2
Pool/BL99                      Pool/BL98                      TangoTest/test
Pool/tcoutinho                 Simulator/BL98
TangoAccessControl/1           TauTest/tautest                DataBaseds/2
MacroServer/tcoutinho          Simulator/BL99
</pre>
<h3>Customized tango error message and introspection</h3>
<p>ITango &lt;https://pypi.python.org/pypi/itango/&gt; intercepts tango exceptions that occur when you do tango operations (ex.: write an attribute with a value outside the allowed limits) and tries to display it in a summarized, user friendly way. If you need more detailed information about the last tango error, you can use the magic command 'tango_error'.</p> 
<pre>ITango [1]: test = Device(&quot;sys/tg_test/1&quot;)
ITango [2]: test.no_value
API_AttrValueNotSet : Read value for attribute no_value has not been updated
For more detailed information type: tango_error
ITango [3]: tango_error
Last tango error:
DevFailed[
DevError[
    desc = 'Read value for attribute no_value has not been updated'
  origin = 'Device_3Impl::read_attributes_no_except'
  reason = 'API_AttrValueNotSet'
severity = tango._tango.ErrSeverity.ERR]
DevError[
    desc = 'Failed to read_attribute on device sys/tg_test/1, attribute no_value'
  origin = 'DeviceProxy::read_attribute()'
  reason = 'API_AttributeFailed'
severity = tango._tango.ErrSeverity.ERR]]
</pre>
<h3>Switching database</h3>
<p>You can switch database simply by executing the 'switchdb &lt;host&gt; [&lt;port&gt;]' magic command.</p> 
<pre>ITango [1]: switchdb
Must give new database name in format &lt;host&gt;[:&lt;port&gt;].
&lt;port&gt; is optional. If not given it defaults to 10000.
Examples:
switchdb homer:10005
switchdb homer 10005
switchdb homer
ITango [2]: db
Database(homer, 10000)
ITango [3]: switchdb bart       # by default port is 10000
ITango [4]: db
Database(bart, 10000)
ITango [5]: switchdb lisa 10005  # you can use spaces between host and port
ITango [6]: db
Database(lisa, 10005)
ITango [7]: switchdb marge:10005   # or the traditional ':'
ITango [8]: db
Database(marge, 10005)
</pre>
<h3>Refreshing the database</h3>
<p>When itango starts up or when the database is switched, a query is made to the tango Database device server which provides all necessary data. This data is stored locally in a itango cache which is used to provide all the nice features. If the Database server is changed in some way (ex: a new device server is registered), the local database cache is not consistent anymore with the tango database. Therefore, itango provides a magic command 'refreshdb' that allows you to reread all tango information from the database.</p> 
<pre>ITango [1]: refreshdb
</pre>
<h3>Storing your favorite tango objects for later usage</h3>
<p><b>Note:</b></p> <p>This feature is not available if you have installed IPython 0.11!</p><p>Since version 7.1.2, <b>DeviceProxy</b>, <b>AttributeProxy</b> and <b>Database</b> became pickable. This means that they can be used by the IPython &lt;http://ipython.org/&gt; 'store' magic command (type 'store?' on the itango console to get information on how to use this command). You can, for example, assign your favorite devices in local python variables and then store these for the next time you startup IPython &lt;http://ipython.org/&gt; with itango profile.</p> 
<pre>ITango [1]: theta = Motor(&quot;BL99_M1&quot;)  # notice how we used tango alias
ITango [2]: store theta
Stored 'theta' (DeviceProxy)
ITango [3]: Ctrl+D
(IPython session is closed and started again...)
ITango [1]: store -r # in some versions of IPython you may need to do this ...
ITango [1]: print theta
DeviceProxy(motor/bl99/1)
</pre>
<h3>Adding itango to your own ipython profile</h3> <h3>Adding itango to the ipython default profile</h3>
<p>Let's assume that you find itango so useful that each time you start ipython, you want itango features to be loaded by default. The way to do this is by editing your default ipython configuration file:</p> <dl> 
<dt>1.</dt> 
<dd>On IPython &lt;= 0.10</dd>
</dl> <p>$HOME/.ipython/ipy_user_conf.py and add the lines 1 and 7.</p><p><b>Note:</b></p> <p>The code shown below is a small part of your $HOME/.ipython/ipy_user_conf.py. It is shown here only the relevant part for this example.</p> 
<pre>import itango
def main():
    # uncomment if you want to get ipython -p sh behaviour
    # without having to use command line switches
    # import ipy_profile_sh
    itango.init_ipython(ip, console=False)
</pre>
<dl> 
<dt>2.</dt> 
<dd>On IPython &gt; 0.10</dd>
</dl> <p>First you have to check which is the configuration directory being used by IPython. For this, in an IPython console type:</p> 
<pre>ITango [1]: import IPython.utils.path
ITango [2]: IPython.utils.path.get_ipython_dir()
&lt;IPYTHON_DIR&gt;
</pre>
<p>now edit &lt;IPYTHON_DIR&gt;/profile_default/ipython_config.py and add the following line at the end to add itango configuration:</p> 
<pre>load_subconfig('ipython_config.py', profile='tango')
</pre>
<p>Alternatively, you could also load itango as an IPython extension:</p> 
<pre>config = get_config()
i_shell_app = config.InteractiveShellApp
extensions = getattr(i_shell_app, 'extensions', [])
extensions.append('itango')
i_shell_app.extensions = extensions
</pre>
<p>for more information on how to configure IPython &gt;= 0.11 please check the IPython configuration &lt;http://ipython.org/ipython-doc/dev/config/ipython.html#configuring-the-ipython-command-line-application&gt;</p>
<p>And now, every time you start ipython:</p> 
<pre>ipython
</pre>
<p>itango features will also be loaded.</p> 
<pre>In [1]: db
Out[1]: Database(homer, 10000)
</pre>
<h3>Adding itango to an existing customized profile</h3>
<p><b>Note:</b></p> <p>This chapter has a pending update. The contents only apply to IPython &lt;= 0.10.</p><p>If you have been working with IPython &lt;http://ipython.org/&gt; before and have already defined a customized personal profile, you can extend your profile with itango features without breaking your existing options. The trick is to initialize itango extension with a parameter that tells itango to maintain the existing options (like colors, command line and initial banner).</p>
<p>So, for example, let's say you have created a profile called nuclear, and therefore you have a file called $HOME/.ipython/ipy_profile_nuclear.py with the following contents:</p> 
<pre>import os
import IPython.ipapi
def main():
    ip = IPython.ipapi.get()
    o = ip.options
    o.banner = &quot;Springfield nuclear powerplant CLI\n\nWelcome Homer Simpson&quot;
    o.colors = &quot;Linux&quot;
    o.prompt_in1 = &quot;Mr. Burns owns you [\\#]: &quot;
main()
</pre>
<p>In order to have itango features available to this profile you simply need to add two lines of code (lines 3 and 7):</p> 
<pre>import os
import IPython.ipapi
import itango
def main():
    ip = IPython.ipapi.get()
    itango.init_ipython(ip, console=False)
    o = ip.options
    o.banner = &quot;Springfield nuclear powerplant CLI\n\nMr. Burns owns you!&quot;
    o.colors = &quot;Linux&quot;
    o.prompt_in1 = &quot;The Simpsons [\\#]: &quot;
main()
</pre>
<p>This will load the itango features into your profile while preserving your profile's console options (like colors, command line and initial banner).</p> <h3>Creating a profile that extends itango profile</h3>
<p><b>Note:</b></p> <p>This chapter has a pending update. The contents only apply to IPython &lt;= 0.10.</p><p>It is also possible to create a profile that includes all itango features and at the same time adds new ones. Let's suppose that you want to create a customized profile called 'orbit' that automatically exports devices of class 'Libera' for the booster accelerator (assuming you are working on a synchrotron like institute ;-). Here is the code for the $HOME/.ipython/ipy_profile_orbit.py:</p> 
<pre>import os
import IPython.ipapi
import IPython.genutils
import IPython.ColorANSI
import itango
import StringIO
def magic_liberas(ip, p=''):
    &quot;&quot;&quot;Lists all known Libera devices.&quot;&quot;&quot;
    data = itango.get_device_map()
    s = StringIO.StringIO()
    cols = 30, 15, 20
    l = &quot;%{0}s %{1}s %{2}s&quot;.format(*cols)
    print &gt;&gt;s, l % (&quot;Device&quot;, &quot;Alias&quot;, &quot;Server&quot;)
    print &gt;&gt;s, l % (cols[0]*&quot;-&quot;, cols[1]*&quot;-&quot;, cols[2]*&quot;-&quot;)
    for d, v in data.items():
        if v[2] != 'Libera': continue
        print &gt;&gt;s, l % (d, v[0], v[1])
    s.seek(0)
    IPython.genutils.page(s.read())
def main():
    ip = IPython.ipapi.get()
    itango.init_ipython(ip)
    o = ip.options
    Colors = IPython.ColorANSI.TermColors
    c = dict(Colors.__dict__)
    o.banner += &quot;\n{Brown}Welcome to Orbit analysis{Normal}\n&quot;.format(**c)
    o.prompt_in1 = &quot;Orbit [\\#]: &quot;
    o.colors = &quot;BlueTango&quot;
    ip.expose_magic(&quot;liberas&quot;, magic_liberas)
    db = ip.user_ns.get('db')
    dev_class_dict = itango.get_class_map()
    if not dev_class_dict.has_key(&quot;Libera&quot;):
        return
    for libera in dev_class_dict['Libera']:
        domain, family, member = libera.split(&quot;/&quot;)
        var_name = domain + &quot;_&quot; + member
        var_name = var_name.replace(&quot;-&quot;,&quot;_&quot;)
        ip.to_user_ns( { var_name : tango.DeviceProxy(libera) } )
main()
</pre>
<p>Then start your CLI with:</p> 
<pre>$ ipython --profile=orbit
</pre>
<p>and you will have something like this [image]</p> <h3>Advanced event monitoring</h3>
<p>With itango it is possible to monitor change events triggered by any tango attribute which has events enabled.</p>
<p>To start monitoring the change events of an attribute:</p> 
<pre>ITango [1]: mon -a BL99_M1/Position
'BL99_M1/Position' is now being monitored. Type 'mon' to see all events
</pre>
<p>To list all events that have been intercepted:</p> 
<pre>ITango [2]: mon
  ID           Device    Attribute            Value       Quality             Time
---- ---------------- ------------ ---------------- ------------- ----------------
   0     motor/bl99/1        state               ON    ATTR_VALID  17:11:08.026472
   1     motor/bl99/1     position            190.0    ATTR_VALID  17:11:20.691112
   2     motor/bl99/1        state           MOVING    ATTR_VALID  17:12:11.858985
   3     motor/bl99/1     position    188.954072857 ATTR_CHANGING  17:12:11.987817
   4     motor/bl99/1     position    186.045533882 ATTR_CHANGING  17:12:12.124448
   5     motor/bl99/1     position    181.295838155 ATTR_CHANGING  17:12:12.260884
   6     motor/bl99/1     position     174.55354729 ATTR_CHANGING  17:12:12.400036
   7     motor/bl99/1     position     166.08870515 ATTR_CHANGING  17:12:12.536387
   8     motor/bl99/1     position     155.77528943 ATTR_CHANGING  17:12:12.672846
   9     motor/bl99/1     position    143.358230136 ATTR_CHANGING  17:12:12.811878
  10     motor/bl99/1     position    131.476140017 ATTR_CHANGING  17:12:12.950391
  11     motor/bl99/1     position    121.555421781 ATTR_CHANGING  17:12:13.087970
  12     motor/bl99/1     position    113.457930987 ATTR_CHANGING  17:12:13.226531
  13     motor/bl99/1     position    107.319423091 ATTR_CHANGING  17:12:13.363559
  14     motor/bl99/1     position    102.928229946 ATTR_CHANGING  17:12:13.505102
  15     motor/bl99/1     position    100.584726495 ATTR_CHANGING  17:12:13.640794
  16     motor/bl99/1     position            100.0    ATTR_ALARM  17:12:13.738136
  17     motor/bl99/1        state            ALARM    ATTR_VALID  17:12:13.743481
ITango [3]: mon -l mot.* state
  ID           Device    Attribute            Value       Quality             Time
---- ---------------- ------------ ---------------- ------------- ----------------
   0     motor/bl99/1        state               ON    ATTR_VALID  17:11:08.026472
   2     motor/bl99/1        state           MOVING    ATTR_VALID  17:12:11.858985
  17     motor/bl99/1        state            ALARM    ATTR_VALID  17:12:13.743481
</pre>
<p>To stop monitoring the attribute:</p> 
<pre>ITango [1]: mon -d BL99_M1/Position
Stopped monitoring 'BL99_M1/Position'
</pre>
<p><b>Note:</b></p> <p>Type 'mon?' to see detailed information about this magic command</p><h2>Author</h2>
<p>Tango Controls</p> <h2>Copyright</h2>
<p>2016, Tango Controls</p>
