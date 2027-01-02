---
title: "cfed(6)"
name: "cfed"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cfed/"
description: "NAME cfed – a level compiler for Crimson Fields"
---

<p> <br/> <br/> <b>NAME</b> <br/> cfed - a level compiler for Crimson Fields</p>
<p> <br/> <br/> <b>SYNOPSIS</b> <br/>
</p>
<p><b>cfed</b> <i>mapsource</i> --tiles <i>tileset</i> --units <i>unitset</i> [-o <i>outfile</i>]</p>
<p><b>cfed</b> {--help | --version}</p>
<p> <br/> <br/> <b>DESCRIPTION</b> <br/>
</p>
<p><b>cfed</b> is the Crimson Fields level compiler.</p>
<p>It creates a *.lev file out of a source file *.src. You can use any standard text editor to create the level source files (for the syntax of those files, see the section called “FILE FORMAT” below). <b>cfed</b> reads the input file and creates the level file. If the name of the output file is not given on the command line, it is created in the same location as the source file with the .src suffix substituted by .lev.</p>
<p> <br/> <br/> <b>OPTIONS</b> <br/>
</p>
<p><b>--help</b></p>
<p>Print a usage message on standard output and exit.</p>
<p><b>--tiles</b> <i>tileset</i></p>
<p>Use the tile definitions from <i>tileset</i> when compiling the map.</p>
<p><b>--units</b> <i>unitset</i></p>
<p>Use the unit definitions from <i>unitset</i> when compiling the map.</p>
<p><b>--version</b></p>
<p>Print version information on standard output and exit.</p>
<p><b>-o</b></p>
<p>Set the name and path of the converted level file.</p>
<p> <br/> <br/> <b>FILE FORMAT</b> <br/>
</p>
<p>A level source file consists of sections. A section is started by the section name in square brackets, i.e. the line</p>
<p>[unit]</p>
<p>starts a unit section. Lines in a section are usually composed like this:</p>
<p>qualifier = value</p>
<p>The only exceptions to this are the <i>map</i> and <i>messages</i> sections. Lines starting with # are considered comments. The following sections exist:</p>
<p> <br/> <br/> <b>mission</b> <br/>
</p>
<p>This section defines some global mission parameters like map size or the graphics set to use. The mission section is mandatory and must appear before the map section in the file. Valid qualifiers are</p>
<p>name</p>
<p>index of a message containing the mission title. This name will be used when presenting the list of available maps to the player. (maximum length 30 characters, mandatory)</p>
<p>mapwidth</p>
<p>[10-200] (mandatory)</p>
<p>mapheight</p>
<p>[10-200] (mandatory)</p>
<p>nextmap</p>
<p>the name of another map (without path and file ending). After the current map has been completed, this new map will be loaded automatically. This tag is only valid for <i>campaign</i> maps.</p>
<p>info</p>
<p>index of the information message that is to be shown when a player requests level information. This message can contain the level name, author, revision, etc.</p>
<p>campaign</p>
<p>indicates whether the map is part of a campaign [0|1]. Default is 0 (not part of a campaign). See also <i>campaignname</i> and <i>campaigninfo</i>.</p>
<p>campaignname</p>
<p>index of the campaign name. It should be set only when the map actually is the first of a campaign. See also <i>campaign</i> and <i>campaigninfo</i>. (mandatory and valid only for the introductory map of a campaign)</p>
<p>campaigninfo</p>
<p>index of the information message for the campaign. This info is displayed when starting a new campaign and should contain a short outline of the background story. It is useful only when the map actually is the first of a campaign. See also <i>campaign</i> and <i>campaignname</i>.</p>
<p>skirmish</p>
<p>indicates whether the map can be played in skirmish mode [0|1]. Default is 1 (true).</p>
<p>players</p>
<p>selects whether the map is intended for play against another human being (2) or against the computer (1). This is for informational purposes only and defaults to 2.</p>
<p>music</p>
<p>name of a soundtrack (either MIDI or Ogg Vorbis) excluding the file type suffix to be played during this map. If the setting is missing, the default track for Crimson Fields will be played.</p>
<p>tileset</p>
<p>tileset file to be used. A tileset contains the map graphics and terrain definitions. The filename must be given without the .tiles suffix. If omitted, the tile set defaults to ´default´.</p>
<p>unitset</p>
<p>unit set file to be used. A unit set contains the unit graphics and definitions. The filename must be given without the .units suffix. If omitted, the unit set defaults to ´default´.</p>
<p> <br/> <br/> <b>map</b> <br/>
</p>
<p>The map section defines the actual map layout. It is a rectangle of the size specified in the <i>mission</i> section, consisting of various symbols which describe a certain map tile type. The map section is mandatory and may not contain comments. The following symbols exist.</p>
<p>.</p>
<p>plains</p>
<p>*</p>
<p>forest</p>
<p>%</p>
<p>mountains</p>
<p>=</p>
<p>shallow water</p>
<p>~</p>
<p>water</p>
<p>-</p>
<p>deep water</p>
<p>#</p>
<p>swamp</p>
<p>&quot;</p>
<p>cliff</p>
<p>0</p>
<p>headquarters, neutral entrance, east</p>
<p>1</p>
<p>headquarters, yellow entrance, east</p>
<p>2</p>
<p>headquarters, blue entrance, east</p>
<p>3</p>
<p>depot, neutral entrance, north</p>
<p>4</p>
<p>depot, yellow entrance, north</p>
<p>5</p>
<p>depot, blue entrance, north</p>
<p>6</p>
<p>factory, neutral entrance, north</p>
<p>7</p>
<p>factory, yellow entrance, north</p>
<p>8</p>
<p>factory, blue entrance, north</p>
<p>9</p>
<p>factory, neutral entrance, east</p>
<p>J</p>
<p>factory, yellow entrance, east</p>
<p>L</p>
<p>factory, blue entrance, east</p>
<p>A</p>
<p>city, yellow</p>
<p>B</p>
<p>city, blue</p>
<p>C</p>
<p>city, neutral</p>
<p>D</p>
<p>headquarters, yellow entrance, west</p>
<p>E</p>
<p>headquarters, blue entrance, west</p>
<p>F</p>
<p>headquarters, neutral entrance, west</p>
<p>G</p>
<p>headquarters, yellow entrance, north</p>
<p>H</p>
<p>headquarters, blue entrance, north</p>
<p>I</p>
<p>headquarters, neutral entrance, north</p>
<p>&gt;</p>
<p>headquarters, east</p>
<p>&lt;</p>
<p>headquarters, west</p>
<p>^</p>
<p>headquarters, north</p>
<p>v</p>
<p>headquarters, south</p>
<p>\</p>
<p>road, se-nw</p>
<p>|</p>
<p>road, s-n</p>
<p>/</p>
<p>road, sw-ne</p>
<p>y</p>
<p>road, sw-n-ne</p>
<p>Y</p>
<p>road, se-n-nw</p>
<p>X</p>
<p>road, s-se-nw-n</p>
<p>x</p>
<p>road, s-sw-n-ne</p>
<p>o</p>
<p>road, sw-nw-ne-se</p>
<p>k</p>
<p>road, sw-s-ne</p>
<p>K</p>
<p>road, s-se-nw</p>
<p>(</p>
<p>road, n-se</p>
<p>)</p>
<p>road, n-sw</p>
<p>]</p>
<p>road, nw-s</p>
<p>[</p>
<p>road, ne-s</p>
<p>n</p>
<p>road, sw-se</p>
<p>u</p>
<p>road, nw-ne</p>
<p>T</p>
<p>road, n-s-se</p>
<p>U</p>
<p>road, n-s-sw</p>
<p>V</p>
<p>road, n-s-ne</p>
<p>W</p>
<p>road, n-s-nw</p>
<p>!</p>
<p>bridge, n-s</p>
<p>`</p>
<p>bridge, sw-ne</p>
<p>´</p>
<p>bridge, se-nw</p>
<p>a</p>
<p>fence, se-nw end</p>
<p>b</p>
<p>fence, nw-se end</p>
<p>c</p>
<p>fence, ne-sw end</p>
<p>d</p>
<p>fence, sw-ne end</p>
<p>e</p>
<p>fence, n-s</p>
<p>f</p>
<p>fence, sw-ne</p>
<p>g</p>
<p>fence, nw-se</p>
<p>h</p>
<p>fence, nw-s</p>
<p>i</p>
<p>fence, ne-s</p>
<p>j</p>
<p>fence, sw-n</p>
<p>l</p>
<p>fence, se-n</p>
<p>m</p>
<p>fence, nw-ne</p>
<p>p</p>
<p>fence, sw-se</p>
<p>There is also an alternative format. If the section is called <i>map-raw</i> instead, the map is defined by giving the hexagon identifiers directly, using the comma as a tile separator. This approach requires intimate knowledge of the tileset used and may break the map if the tileset changes. The format has been created because there are now more tiles than can be represented with single ASCII characters.</p>
<p> <br/> <br/> <b>player</b> <br/>
</p>
<p>This can be used to set some player definitions. There may be a maximum of two player sections in a file. The first section encountered corresponds to the first player, the next to the second. Valid qualifiers are</p>
<p>name</p>
<p>index of a message containing the player name (mandatory, maximum length 20 characters)</p>
<p>briefing</p>
<p>index of the player´s briefing message. The briefing can be reviewed during the game by choosing the Briefing item from the Game Menu. It is also recommended to create a <i>message</i> event to tell the players about their objectives on the first turn (see <i>event</i> and <i>messages</i> sections below). If omitted defaults to -1, meaning that no briefing is available.</p>
<p>fcolor</p>
<p>foreground color to use for this player in the format <i>r,g,b</i>, e.g. 255,0,0 for red. The default player colors match the default unit set, but different sets may use different color schemes (also see <i>bcolor</i>).</p>
<p>bcolor</p>
<p>background color to use for this player in the format <i>r,g,b</i>, e.g. 0,0,255 for blue. The default player colors match the default unit set, but different sets may use different color schemes (also see <i>fcolor</i>).</p>
<p> <br/> <br/> <b>unit</b> <br/>
</p>
<p>Each of these sections creates a unit on the map. Loaded transporter units must be specified before any units they carry. Valid qualifiers for units are</p>
<p>pos</p>
<p>location of the unit on the map. If there is a building at the given location, the unit will be put in. It is also possible to let units begin inside a transport. In that case you have to make sure, however, that in the level file the transport is declared before the carried unit [x/y]. (mandatory)</p>
<p>id</p>
<p>unique unit identifier [0-10000]. (mandatory)</p>
<p>type</p>
<p>unit type definition to use for this unit. Known definitions for the default unit set are <i>Infantry</i>, <i>Medium Tanks</i>, <i>Heavy Tanks</i>, <i>Anti-Aircraft Tanks</i>, <i>Anti-Aircraft Guns</i>, <i>Artillery</i>, <i>Mines</i>, <i>Patrol Boats</i>, <i>Fighter Squadron</i>, <i>Personnel Carriers</i>, <i>Troopships</i>, <i>Transport Planes</i>, <i>Scouts</i>, <i>Interceptors</i>, <i>Bunkers</i>, <i>Torpedo Boats</i>, <i>Bomber Wing</i>, <i>Hovercraft</i>, <i>Gunships</i>, <i>Troop Train</i>, <i>Rail Guns</i>, <i>Armoured Train</i>, <i>Submarines</i>, and <i>Aircraft Carriers</i>. (mandatory)</p>
<p>player</p>
<p>unit controller [1|2]. (mandatory)</p>
<p>size</p>
<p>number of vehicles for this unit [1-6]. Defaults to 6 (undamaged).</p>
<p>xp</p>
<p>experience level this unit starts at [0-6]. Defaults to 0 (Rookie, no experience).</p>
<p>face</p>
<p>direction the unit is heading [0-5]. Directions are numbered clockwise from North (0) to Northwest (5). Defaults are North (0) for units controlled by player 1, and South (3) for the second player.</p>
<p>crystals</p>
<p>amount of crystals the unit carries. This may only be given for transports and defaults to 0.</p>
<p> <br/> <br/> <b>building</b> <br/>
</p>
<p>A building section is required to actually create a building (sometimes also called a shop) on the map that units can enter. This is not automatically done by placing the symbol for a building entrance in the map section.</p>
<p>pos</p>
<p>location of the building entrance on the map [x/y]. (mandatory)</p>
<p>id</p>
<p>unique building identifier [0-10000]. (mandatory)</p>
<p>player</p>
<p>building controller [1|2|0]. Units starting in unaligned buildings are automatically tagged unaligned as well. (mandatory)</p>
<p>type</p>
<p>type of building. Units can be repaired in buildings of type <i>Workshop</i>. New units can be produced in buildings of type <i>Factory</i>. A building may have multiple types. Defaults to <i>Depot</i>, meaning no special attributes. In addition to these attributes, a shop which produces crystals is (automatically) called a <i>Mine</i>.</p>
<p>name</p>
<p>index of a message containing the shop name (mandatory, maximum length 30 characters)</p>
<p>mining</p>
<p>amount of crystals produced each turn [0-1000]. Defaults to 0. If given, implies type <i>Mine</i>.</p>
<p>capacity</p>
<p>maximum amount of crystals [0-10000]. Defaults to 1000.</p>
<p>crystals</p>
<p>amount of crystals in stock [0-capacity]. Defaults to 0.</p>
<p>factory</p>
<p>name of a unit type definition that can be built here. If given, implies type = factory. Multiple <i>factory</i> lines may be given for a shop.</p>
<p>minweight</p>
<p>weight of the smallest unit allowed to enter the building [0-99]. Defaults to 0.</p>
<p>maxweight</p>
<p>weight of the heaviest unit allowed to enter the building [0-99]. Defaults to 99.</p>
<p> <br/> <br/> <b>event</b> <br/>
</p>
<p>Events provide a way to interact with players during a game. They can cause actions like points being awarded or messages being displayed under certain conditions. The event type defines what happens, the event trigger controls when (or if) the event is executed.</p>
<p><b>Event Types</b></p>
<p>configure</p>
<p>dynamically change the setting for various internal strings during the course of a game, e.g. the players´ mission briefings.</p>
<p>createunit</p>
<p>create a unit somewhere on the map.</p>
<p>destroyunit</p>
<p>destroy a unit and remove it from the map.</p>
<p>manipulateevent</p>
<p>modify event internals. Currently this can be used to dynamically enable or disable an event.</p>
<p>message</p>
<p>display a message.</p>
<p>mining</p>
<p>set the amount of crystals for a building.</p>
<p>research</p>
<p>make a new unit type available for production in a factory, or remove it from the list of available units.</p>
<p>score</p>
<p>award points to a player.</p>
<p>sethex</p>
<p>change a tile on the map.</p>
<p>settimer</p>
<p>dynamically adjust the <i>timer</i> trigger of another event.</p>
<p><b>Event Triggers</b></p>
<p>handicap</p>
<p>the event is executed if the set handicap matches the current game settings. Usually such an event is triggered immediately on the first turn or not at all. You can, however, combine multiple events (e.g. a <i>handicap</i> and a <i>timer</i> trigger) to change the default behaviour.</p>
<p>havebuilding</p>
<p>the event is executed when the player controls a certain building at a specified time.</p>
<p>havecrystals</p>
<p>the event is executed when the player owns a certain amount of crystals.</p>
<p>haveunit</p>
<p>the event is executed when the player controls a certain unit at a specified time.</p>
<p>timer</p>
<p>the event is unconditionally executed at the specified time.</p>
<p>unitdestroyed</p>
<p>the event is executed when a specified unit is destroyed or captured by the enemy.</p>
<p>unitposition</p>
<p>the event is executed when a specified unit ends its move on a certain target hex.</p>
<p>The following list contains generic qualifiers which are valid for all event types.</p>
<p><b>Qualifiers</b></p>
<p>id</p>
<p>unique event identifier [0-200]. (mandatory)</p>
<p>type</p>
<p>event type (mandatory, see below).</p>
<p>trigger</p>
<p>event trigger (mandatory). This describes the circumstances under which the event is executed (see below).</p>
<p>message</p>
<p>index of a message to be displayed when the event occurs.</p>
<p>title</p>
<p>title of the message window. Only useful when a message is shown.</p>
<p>depend</p>
<p>identifier of another event. This makes the current event depend on the given event. Prior to event execution, the trigger conditions for both events are checked, and the event is activated only if both checks are successful. Mutual, circular, and transitive dependencies are supported.</p>
<p>discard</p>
<p>identifier of another event. When the current event is executed, the given event is discarded from the event stack and removed from the mission.</p>
<p>flags</p>
<p>event flags. Currently, the only available flag is 1 (disable). A disabled event will never execute, regardless of the trigger conditions.</p>
<p>In addition there are special qualifiers which can only be used with certain event types or triggers. All of these are mandatory if nothing else is stated.</p>
<p>action (manipulateevent, mining, research)</p>
<p>For <i>manipulateevent</i> this defines how to handle the specified flags. A value of 0 will set, 1 will clear, and 2 will toggle the flags.</p><p>For <i>mining</i> 0 will set the crystal storage to an absolute amount, 1 will modify the current amount by the given number, 2 will set the mining rate, i.e. the amount mined each turn, and 3 will change the current mining rate by the given value. Minimum mining rate is 0, maximum is 200.</p>
<p>For <i>research</i> 0 allows and 1 disallows producing the specified unit type. Default is 0.</p> <p>building (mining, research)</p>
<p>Identifier of the building referenced in the event.</p>
<p>crystals (mining)</p>
<p>Amount of crystals. The <i>action</i> flag controls how this number is actually interpreted.</p>
<p>eflags (manipulateevent)</p>
<p>Event flags to be modified. Currently the only legal value for this is 1, the disable flag, which can be used to deactivate an event. Disabled events won´t be triggered even if their trigger conditions are met.</p>
<p>event (manipulateevent, settimer)</p>
<p>Identifier of the event to be modified.</p>
<p>face (createunit)</p>
<p>Direction the created unit faces [0-5]. Directions are numbered clockwise from North (0) to Northwest (5). Optional, defaults to 0.</p>
<p>offset (settimer)</p>
<p>Offset to use when adjusting the timer. 0 means absolute, i.e. set the trigger <i>ttime</i> to the value of <i>time</i>. 1 means execution time, i.e. set it to the value of <i>time</i> plus the current time index when executing the event. 2 means current trigger configuration, i.e. add the <i>time</i> to the trigger <i>ttime</i>. Note that if the target event is disabled, <i>settimer</i> will automatically enable it.</p>
<p>othermsg (score)</p>
<p>For score events, one often wants to show a message not only to the player who benefits from the event but also to his opponent. Instead of creating a separate <i>message</i> event with inverted trigger conditions you can use this qualifier and <i>othertitle</i> to do just that (optional).</p>
<p>othertitle (score)</p>
<p>Index of the message title for the other player (optional, see <i>othermsg</i>)</p>
<p>owner (destroyunit)</p>
<p>Only destroy the unit if it is controlled by this player [1,2,-1]. Optional, default is any player (-1).</p>
<p>pos (createunit)</p>
<p>hex to create the unit on. The unit will only be created if the target hex is empty at creation time or there is a shop or a valid transporter which is controlled by the player for whom the event is set up [x/y].</p>
<p>pos (destroyunit)</p>
<p>hex to destroy the unit on [x/y]. The <i>pos</i> parameter can only be used if <i>unit</i> is -1.</p>
<p>pos (message)</p>
<p>hex to focus the display on when showing the message [x/y] (optional). If this parameter is absent the game will try to guess a suitable hex from the trigger data, e.g. a <i>havebuilding</i> trigger will cause it to use the shop location.</p>
<p>pos (sethex)</p>
<p>hex to change. If the hex is occupied by a unit at the time the event is executed it may end up on terrain it would not normally be able to enter [x/y].</p>
<p>setting (configure)</p>
<p>Name of the setting you wish to change. Valid names are <i>briefing1</i> for the briefing for the first player, <i>briefing2</i> for the objectives for the second player, and <i>nextmap</i> for the next mission in a campaign.</p>
<p>size (createunit)</p>
<p>Unit group size [1-6]. Optional, defaults to 6.</p>
<p>success (score)</p>
<p>Amount of success points the player receives when the event occurs. Any player with a success score of 100 or more wins the game.</p>
<p>unit (createunit, research)</p>
<p>Name of a unit type specification to build or make available, respectively.</p>
<p>unit (destroyunit)</p>
<p>Identifier of the unit to be destroyed. Set to -1 and configure the <i>pos</i> parameter to destroy a unit in a specified location instead.</p>
<p>tbuilding (havebuilding, havecrystals)</p>
<p>Identifier of the building to be controlled. For <i>havecrystals</i> this parameter may be set to -1 to check all shops a player controls, or to -2 to check all shops and all transporters anywhere on the map.</p>
<p>tcrystals (havecrystals)</p>
<p>Amount of crystals needed to trigger the event [-5000-5000]. If the amount given is greater than 0 the player needs at least that many crystals. If it is negative, the event occurs when the player´s resources drop below the absolute number.</p>
<p>thandicap (handicap)</p>
<p>Handicap setting to trigger the event [1 (none)|2 (player 1 handicapped)|4 (player 2 handicapped)]. You can add up the numbers to trigger on more than one setting.</p>
<p>tile (sethex)</p>
<p>Identifier of the terrain the target hex will be changed to.</p>
<p>time (settimer)</p>
<p>Time index. The <i>offset</i> flag controls in what way this number is used to adjust the targeted trigger.</p>
<p>towner (havebuilding, havecrystals, haveunit, unitdestroyed, unitposition)</p>
<p>The event will only occur if the owner of the building or unit is the same as the player specified here [1|2]. For the <i>unitdestroyed</i> trigger it is only required if <i>tunit</i> is -1. In this case you can select the player whose units have to be destroyed to activate the event. This setting may be omitted and defaults to the player not owning the event, while for <i>havecrystals</i> and <i>unitposition</i> the default is the player owning the event. You must supply this key for the other two trigger types.</p>
<p>ttime (havebuilding, haveunit, timer)</p>
<p>Time at which the event conditions should be checked. For <i>timer</i> the event will always be executed at this time. Time calculation starts with 0 at the start of a mission and increases by 1 each time the players change. The movement phase of player 2 on turn 10 is at time index 19 ((turn - 1) * 2 + (player - 1)), for example. (mandatory only for <i>timer</i>. If omitted for the other triggers, the condition will be checked each turn.)</p>
<p>tunit (haveunit, unitdestroyed, unitposition)</p>
<p>Identifier of the unit to be targeted. For <i>unitdestroyed</i> and <i>unitposition</i> this may take a value of -1 which will activate the event when all enemy units have been destroyed or any unit controlled by this player has reached the destination hex, respectively. For these two triggers you can also use a unit type, e.g. <i>Infantry</i> to target an entire unit class.</p>
<p>tpos (unitposition)</p>
<p>Coordinates of the target hex [x/y]</p>
<p>value (configure)</p>
<p>Index of the message to use as the new briefing when changing a briefing, file name of the next mission (excluding the suffix) when setting the next map.</p>
<p>xp (createunit)</p>
<p>Initial experience level [0-6]. Optional, defaults to 0.</p>
<p> <br/> <br/> <b>messages</b> <br/>
</p>
<p>The <i>messages</i> section contains all text messages that may possibly be displayed in the course of a mission. The format of this section differs from that of the other sections. Here is an excerpt from an imaginary level file.</p>
 <pre>[messages(en)]
This is a message.
% this line separates messages
This is the second message.
% separator lines can be used for comments
This is the third message,
containing a line break.
[/messages] this marks the end of the messages section
  </pre> <p>The two characters in brackets identify the language messages in this section are written in. There is one messages section for each language the mission supports. The <i>(en)</i> in the section title shows that this section contains English messages. All messages must be encoded in UTF-8.</p>
<p> <br/> <br/> <b>EXAMPLE</b></p>
 <pre>### This is a simple example mission file
[mission]
# mission title is &quot;The Great Example&quot;
name = 5
mapwidth = 11
mapheight = 10
# the first message in the [messages] section
# will be used as level information
info = 0
# we use the default tileset and unit set so we could
# omit the next two lines
tileset = default
unitset = default
[map]
***...***..
**...****.=
*&lt;^1n]*..==
**v..(..==~
***...].=~~
#=#.==!====
======(]...
%*.=...E^&gt;.
%%..%...v..
%%%%.%...**
### first player - The Good
[player]
name = 6
# second message is briefing for this player
briefing = 1
### second player - The Bad
[player]
name = 7
# third message is briefing for this player
briefing = 2
### units for player 1
[unit]
# this unit will start in the building
pos = 3/2
player = 1
id = 0
type = Infantry
[unit]
pos = 5/4
player = 1
id = 1
type = Medium Tanks
[unit]
pos = 6/3
player = 1
id = 2
type = Medium Tanks
[unit]
pos = 3/2
player = 1
id = 3
type = Scouts
### units for player 2
[unit]
pos = 7/7
player = 2
id = 10
type = Anti-Aircraft Tanks
[unit]
pos = 6/6
player = 2
id = 11
type = Personnel Carriers
[unit]
pos = 7/6
player = 2
id = 12
type = Infantry
[unit]
pos = 7/7
player = 2
id = 13
type = Heavy Tanks
### buildings
# HQ of the Good
[building]
name = 8
pos = 3/2
id = 0
player = 1
# can repair units here
type = workshop
crystals = 25
# HQ of the Bad
[building]
name = 9
pos = 7/7
id = 1
player = 2
# can repair and build units
type = workshop
type = factory
# the following units can be built
factory = personnel carriers
factory = anti-aircraft guns
factory = bomber wing
crystals = 25
### events
# player 1 wins if he conquers
# the enemy building at any time...
[event]
type = score
id = 0
player = 1
trigger = havebuilding
tbuilding = 1
towner = 1
# the next line could be left out
ttime = -1
success = 100
message = 3
title = 4
# ...or destroys all enemy units
[event]
type = score
id = 1
player = 1
trigger = unitdestroyed
tunit = -1
success = 100
# player 2 wins if he conquers
# the enemy building at any time...
[event]
type = score
id = 2
player = 2
trigger = havebuilding
tbuilding = 0
towner = 2
success = 100
message = 3
title = 4
# ...or destroys all enemy units as well
[event]
type = score
id = 3
player = 2
trigger = unitdestroyed
tunit = -1
success = 100
# display briefings on first turn
#
[event]
type = message
id = 4
player = 1
trigger = timer
ttime = 0
title = 5
message = 1
# Even though time index 0 is during player 1´s phase
# we want to trigger the message for player 2 as well.
# This way it gets queued for display during the turn
# replay. Otherwise player 2 would only see the briefing
# after his replay.
[event]
type = message
id = 5
player = 2
trigger = timer
ttime = 0
title = 5
message = 2
# we want to support difficulty levels (handicaps)
#
# if player 1 is handicapped we allocate some more
# crystals to players 2´s factory
[event]
type = mining
id = 6
player = 2
trigger = handicap
# 1 is no handicap, 2 is player 1, 4 is player 2
thandicap = 2
building = 1
action = 1
crystals = 35
# if player 2 is handicapped player 1 gets another tank
[event]
type = createunit
id = 7
player = 1
trigger = handicap
thandicap = 4
unit = Medium Tanks
pos = 3/2
### english messages
[messages(en)]
The Great Example
Revision 6 (16-08-2004)
by Jens Granseuer &lt;jensgr@gmx.net&gt;
%
This is a nice introductory message, so that player 1 knows what he is expected to do. Word wraps are done automatically, so don´t include line breaks if you don´t want them. So, Player 1, let´s take them apart:
Either conquer the enemy headquarters or destroy all their troops.
%
This should present the situation to player 2.
You are being attacked. Defend yourself. The attack is considered repelled if you gain control of the enemy headquarters or the entire attacking army is no more.
%
This is the success message for conquering the enemy headquarters.
Congratulations!
%
Hip! Hip! Hurrah!
%
The Great Example
%
The Good
%
The Bad
%
HQ of the Good
%
HQ of the Bad
[/messages]</pre> <p> <br/> <br/> <b>NOTES</b> <br/>
</p>
<p>The file format of level files (source and data) is subject to change without notice. If you get an error &quot;File not of the required type&quot;, it mostly should be sufficient to feed the appropriate source file to <b>cfed</b> again to create a valid level file. However, no promises are being made. You have been warned!</p>
<p><b>cfed</b> will eventually be phased out in favour of <b>CoMET</b>, the graphical map editor for <b>crimson</b>.</p>
<p> <br/> <br/> <b>SEE ALSO</b> <br/>
</p>
<p><b>crimson</b>(6), <b>bi2cf</b>(6)</p>
<p> <br/> <br/> <b>COPYRIGHT</b> <br/>
</p>
<p>Copyright © 2000-2007 Jens Granseuer</p>
<p>This software is distributed under the terms of the <b>GNU General Public License</b>[1] (GPL).</p>
<p> <br/> <br/> <b>AUTHOR</b> <br/>
</p>
<p><b>Jens Granseuer</b> &lt;jensgr@gmx.net&gt;</p>
<p>Author.</p>
<p> <br/> <br/> <b>NOTES</b> <br/>
</p>
<dl> 
<dt> 1.</dt> 
<dd>GNU General Public License</dd>
</dl>
<p>http://www.gnu.org/copyleft/gpl.html</p>
