---
title: "lxpanel.hints(5)"
name: "lxpanel-hints"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lxpanel-hints/"
description: "lxpanel.hints – Configuration hints for lxpanel plugins"
---

<p>lxpanel.hints - Configuration hints for lxpanel plugins</p>
 <h2>Description</h2>
<p>This text collects some background information for configuration of plugins available for <b><a href="/docs/linux/man/1-lxpanel/">lxpanel</a></b>(1).</p>
<p>The templates below use keywords <i>boolean</i>, <i>integer</i>, and <i>string</i> to denote the expected type of value for each instance. Currently <i>boolean</i> supports only <b>0</b> and <b>1</b> values. A few exceptions below are using explicit values in order to clarify the common usage. The plugins are introduced by name in a semi-random fashion. In practice a mixture of different stanzas <i>Plugin</i> are written in the order that they are to produce in the actual panel on the desktop.</p> <h2>Available plugins</h2>
<p><b>menu</b></p>
<dl> 
 
<dd>Plugin { <br/> type = menu <br/> Config { <br/> name = <i>string</i> <br/> image = <i>string</i> <p> <br/> system { <br/> }</p> <p> <br/> separator { <br/> }</p> <p> <br/> item { <br/> command = <i>string</i> <br/> image = <i>string</i> <br/> } <br/> } <br/> }</p>  </dd>
</dl>
<p><b>dirmenu</b></p>
<dl> 
 
<dd>Plugin { <br/> type = dirmenu <br/> Config { <br/> name = <i>string</i> <br/> image = <i>string</i> <br/> path = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>taskbar</b></p>
<dl> 
 
<dd>Plugin { <br/> type = taskbar <p> <br/> expand = <i>integer</i> <br/> LaunchTaskBarMode = <i>integer</i> <br/> Config { <br/> tooltips = <i>boolean</i> <br/> IconsOnly = <i>boolean</i> <br/> ShowAllDesks = <i>boolean</i> <br/> SameMonitorOnly = <i>boolean</i> <br/> UseMouseWheel = <i>boolean</i> <br/> UseUrgencyHint = <i>boolean</i> <br/> FlatButton = <i>boolean</i> <br/> GroupedTasks = <i>boolean</i> <br/> DisableUpscale = <i>boolean</i> <br/> UseSmallerIcons = <i>boolean</i> <br/> MaxTaskWidth = <i>integer</i> <br/> spacing = <i>integer</i> <br/> } <br/> }</p>  </dd>
</dl>
<p><b>launchbar</b></p>
<dl> 
 
<dd>Plugin { <br/> type = launchbar <br/> Button { <br/> image = <i>string</i> <br/> tooltip = <i>string</i> <br/> action = <i>string</i> <br/> path = <i>string</i> <br/> terminal = <i>boolean</i> <br/> } <br/> Button { <br/> id = lxde-logout.desktop <br/> } <br/> }  </dd>
</dl>
<p><b>wincmd</b></p>
<dl> 
 
<dd>Plugin { <br/> type = wincmd <br/> Config { <br/> image = <i>string</i> <br/> Button1 = <i>string</i> <br/> Button2 = <i>string</i> <br/> Toggle = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>space</b></p>
<dl> 
 
<dd>Plugin { <br/> type = space <br/> expand = <i>integer</i> <br/> Config { <br/> Size = <i>integer</i> <br/> } <br/> }  </dd>
</dl>
<p><b>pager</b></p>
<dl> 
 
<dd>Plugin { <br/> type = pager <br/> }  </dd>
</dl>
<p><b>batt</b></p>
<dl> 
 
<dd>Plugin { <br/> type = batt <br/> Config { <br/> BatteryNumber = <i>integer</i> <br/> HideIfNoBattery = <i>boolean</i> <br/> ShowExtendedInformation = <i>boolean</i> <br/> AlarmCommand = <i>string</i> <br/> AlarmTime = <i>integer</i> <br/> BorderWidth = <i>integer</i> <br/> Size = <i>integer</i> <br/> BackgroundColor = <i>string</i> <br/> ChargingColor1 = <i>string</i> <br/> ChargingColor2 = <i>string</i> <br/> DischargingColor1 = <i>string</i> <br/> DischargingColor2 = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>kbled</b></p>
<dl> 
 
<dd>Plugin { <br/> type = kbled <br/> Config { <br/> ShowCapsLock = <i>integer</i> <br/> ShowNumLock = <i>integer</i> <br/> ShowScrollLock = <i>integer</i> <br/> } <br/> }  </dd>
</dl>
<p><b>dclock</b></p>
<dl> 
 
<dd>Plugin { <br/> type = dclock <br/> Config { <br/> ClockFmt = <i>string</i> <br/> TooltipFmt = <i>string</i> <br/> Action = <i>string</i> <br/> BoldFont = <i>boolean</i> <br/> IconOnly = <i>boolean</i> <br/> CenterText = <i>boolean</i> <br/> } <br/> }  </dd>
</dl>
<p><b>cpu</b></p>
<dl> 
 
<dd>Plugin { <br/> type = cpu <br/> }  </dd>
</dl>
<p><b>cpufreq</b></p>
<dl> 
 
<dd>Plugin { <br/> type = cpufreq <br/> }  </dd>
</dl>
<p><b>monitors</b></p>
<dl> 
 
<dd>Plugin { <br/> type = monitors <br/> Config { <br/> DisplayCPU = <i>integer</i> <br/> DisplayRAM = <i>integer</i> <br/> Action = <i>string</i> <br/> CPUColor = <i>string</i> <br/> RAMColor = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>thermal</b></p>
<dl> 
 
<dd>Plugin { <br/> type = thermal <br/> Config { <br/> NormalColor = <i>string</i> <br/> Warning1Color = <i>string</i> <br/> Warning2Color = <i>string</i> <br/> Sensor = <i>string</i> <br/> AutomaticLevels = <i>integer</i> <br/> Warning1Temp = <i>integer</i> <br/> Warning2Temp = <i>integer</i> <br/> AutomaticSensor = <i>integer</i> <br/> } <br/> }  </dd>
</dl>
<p><b>deskno</b></p>
<dl> 
 
<dd>Plugin { <br/> type = deskno <br/> Config { <br/> BoldFont = <i>integer</i> <br/> WMLabels = <i>integer</i> <br/> } <br/> }  </dd>
</dl>
<p><b>netstatus</b></p>
<dl> 
 
<dd>Plugin { <br/> type = netstatus <br/> Config { <br/> iface = <i>string</i> <br/> configtool = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>xkb</b></p>
<dl> 
 
<dd>Plugin { <br/> type = xkb <br/> Config { <br/> DisplayType = <i>integer</i> <br/> PerWinLayout = <i>boolean</i> <br/> NoResetOpt = = <i>boolean</i> <br/> KeepSysLayouts = <i>boolean</i> <br/> Model = <i>string</i> <br/> LayoutsList = <i>string</i> <br/> VariantsList = <i>string</i> <br/> ToggleOpt = <i>string</i> <br/> AdvancedOpt = <i>string</i> <br/> FlagSize = <i>integer</i> <br/> } <br/> }  </dd>
</dl>
<p><b>volume</b></p>
<dl> 
 
<dd>Plugin { <br/> type = volume <br/> Config { <br/> MixerCommand = <i>string</i> <br/> MixerCommandTerm = <i>boolean</i> <br/> UseAlsamixerVolumeMapping = <i>integer</i> <br/> CardNumber = <i>integer</i> <br/> MasterChannel = <i>string</i> <br/> MuteButton = <i>string</i> <br/> SliderButton = <i>string</i> <br/> MixerButton = <i>string</i> <br/> VolumeUpKey = <i>string</i> <br/> VolumeDownKey = <i>string</i> <br/> VolumeMuteKey = <i>string</i> <br/> } <br/> }  </dd>
</dl>
<p><b>weather</b></p>
<dl> 
 
<dd>Plugin { <br/> type = weather <br/> Config { <br/> alias = <i>string</i> <br/> city = <i>string</i> <br/> state = <i>string</i> <br/> country = <i>string</i> <br/> woeid = <i>string</i> <br/> units = <i>string</i> <br/> interval = <i>integer</i> <br/> enabled = <i>integer</i> <br/> } <br/> }</dd>
</dl> <h2>Configuration files</h2>
<dl> 
<dt><i>~/.config/lxpanel/&quot;profile-name&quot;/panels/panel</i></dt> 
<dd>User specific panel specification. The name of the profile is passed to <b>lxpanel</b> using the switch '--profile'. If none specified then name &quot;<i>default</i>&quot; will be used.</dd> 
<dt><i>/etc/xdg/lxpanel/&quot;profile-name&quot;/panels/panel</i></dt> 
<dd>System default panel specification if no panels are defined in user configuration directory.</dd>
</dl> <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-lxpanel/">lxpanel</a></b>(1), <b><a href="/docs/linux/man/1-lxpanelctl/">lxpanelctl</a></b>(1)</p> <h2>Bugs</h2>
<p>There ought to be some. Do point them out! The Debian package maintainer will take necessary steps and actions.</p>
 <h2>Author</h2>
<p>This text was compiled for Debian GNU/Linux by Mats Erik Andersson. It may be used also by others, but the text underlies the same licensing as <b>lxpanel</b> itself does.</p>
