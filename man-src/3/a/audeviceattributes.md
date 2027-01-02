---
title: "AuDeviceAttributes(3)"
name: "audeviceattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audeviceattributes/"
description: "AuDeviceAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuDeviceAttributes</b> - device attributes structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuDeviceAttributes <br/> { <br/> . . . <br/> }<b>AuDeviceAttributes</b>;</p> <h2><b>Members</b></h2>
<p>Do not dereference the members of the <b>AuDeviceAttributes</b> structure directly. Instead use the access macros.</p>
<p><i>da</i> is a pointer to a <b>AuDeviceAttributes</b> structure.</p>
<dl> 
<dt><b>AuDeviceValueMask</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating what attributes are present. This is a bitwise inclusive OR of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCompCommonFormatMask</b>, <b>AuCompCommonNumTracksMask</b>, <b>AuCompCommonAccessMask</b>, <b>AuCompCommonDescriptionMask</b>, <b>AuCompDeviceMinSampleRateMask</b>, <b>AuCompDeviceMaxSampleRateMask</b>, <b>AuCompDeviceLocationMask</b>, <b>AuCompDeviceGainMask</b>, <b>AuCompDeviceLineModeMask</b>, and <b>AuCompDeviceChildrenMask</b>.</dd> 
<dt><b>AuDeviceChangableMask</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating which attributes can be changed. This is a bitwise inclusive OR of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCompCommonFormatMask</b>, <b>AuCompCommonNumTracksMask</b>, <b>AuCompCommonAccessMask</b>, <b>AuCompCommonDescriptionMask</b>, <b>AuCompDeviceMinSampleRateMask</b>, <b>AuCompDeviceMaxSampleRateMask</b>, <b>AuCompDeviceLocationMask</b>, <b>AuCompDeviceGainMask</b>, <b>AuCompDeviceLineModeMask</b>, and <b>AuCompDeviceChildrenMask</b>.</dd> 
<dt><b>AuDeviceIdentifier</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuFlowID</b> ID of the device.</dd> 
<dt><b>AuDeviceKind</b>(<i>da</i>)</dt> 
<dd>Accesses the int value indicating the kind of component. Devices are either <b>AuComponentKindPhysicalInput</b> or <b>AuComponentKindPhysicalOutput</b>.</dd> 
<dt><b>AuDeviceUse</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating what uses of the device are permitted. This is a bitwise inclusive OR of these constants: <b>AuComponentUseImportMask</b> and <b>AuComponentUseExportMask</b>.</dd> 
<dt><b>AuDeviceFormat</b>(<i>da</i>)</dt> 
<dd>Accesses the int value indicating the audio data format the device uses. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatLinearSigned16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><b>AuDeviceNumTracks</b>(<i>da</i>)</dt> 
<dd>Accesses the int value indicating the number of tracks the device supports.</dd> 
<dt><b>AuDeviceAccess</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating what kinds of access are allowed. This is a bitwise inclusive OR of these constants: <b>AuAccessImportMask</b>, <b>AuAccessExportMask</b>, <b>AuAccessDestroyMask</b>, and <b>AuAccessListMask</b>.</dd> 
<dt><b>AuDeviceDescription</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuString</b> structure containing a textual description of the device.</dd> 
<dt><b>AuDeviceMinSampleRate</b>(<i>da</i>)</dt> 
<dd>Accesses the unsigned int value indicating the minimum sample rate supported by the device.</dd> 
<dt><b>AuDeviceMaxSampleRate</b>(<i>da</i>)</dt> 
<dd>Accesses the unsigned int value indicating the maximum sample rate supported by the device.</dd> 
<dt><b>AuDeviceLocation</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating the location of the device. This is a bitwise inclusive OR of these constants: <b>AuDeviceLocationLeftMask</b>, <b>AuDeviceLocationCenterMask</b>, <b>AuDeviceLocationRightMask</b>, <b>AuDeviceLocationTopMask</b>, <b>AuDeviceLocationMiddleMask</b>, <b>AuDeviceLocationBottomMask</b>, <b>AuDeviceLocationBackMask</b>, <b>AuDeviceLocationFrontMask</b>, <b>AuDeviceLocationInternalMask</b>, and <b>AuDeviceLocationExternalMask</b></dd> 
<dt><b>AuDeviceGain</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuFixedPoint</b> value with the current hardware amplification level.</dd> 
<dt><b>AuDeviceLineMode</b>(<i>da</i>)</dt> 
<dd>Accesses the <b>AuInt32</b> value indicating the current line mode (input device only).</dd> 
<dt><b>AuDeviceNumChildren</b>(<i>da</i>)</dt> 
<dd>Accesses the int value indicating the number of subcomponents of the device.</dd> 
<dt><b>AuDeviceChildren</b>(<i>da</i>)</dt> 
<dd>Accesses the list of <b>AuDeviceID</b>'s of the subcomponents of the device.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuDeviceAttributes</b> structure describes the physical hardware interface.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetDeviceAttributes</b>, <b>AuListDevices</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
