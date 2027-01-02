---
title: "SupportedHBAAPIs(3)"
name: "supportedhbaapis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-supportedhbaapis/"
description: "SupportedHBAAPIs – Supported HBA API Functions"
---

<p>SupportedHBAAPIs – Supported HBA API Functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>HBA_UINT32 HBA_GetVersion (void) Return the version of the HBA API specification with which this library is compliant. HBA_STATUS HBA_LoadLibrary (void) Perform initialization of library. HBA_STATUS HBA_FreeLibrary (void) Free system resources that library has used. HBA_UINT32 HBA_GetWrapperLibraryAttributes (HBA_LIBRARYATTRIBUTES *attributes) Return attributes of the OS specific HBA API library. HBA_UINT32 HBA_GetVendorLibraryAttributes (HBA_UINT32 adapter_index, HBA_LIBRARYATTRIBUTES *attributes) Return attributes of the vendor specific HBA API library. HBA_UINT32 HBA_GetNumberOfAdapters (void) Return number of adapters. void HBA_RefreshInformation (HBA_HANDLE handle) Refresh information of an adapter. void HBA_RefreshAdapterConfiguration (void) Refresh information about configured adapters. void HBA_ResetStatistics (HBA_HANDLE handle, HBA_UINT32 portindex) According to FC-HBA this function is obsolete. HBA_STATUS HBA_GetAdapterName (HBA_UINT32 adapterindex, char *pAdaptername) Return name that identifies an adapter. HBA_HANDLE HBA_OpenAdapter (char *pAdaptername) Open an adapter. void HBA_CloseAdapter (HBA_HANDLE handle) Close an open adapter. HBA_STATUS HBA_GetAdapterAttributes (HBA_HANDLE handle, HBA_ADAPTERATTRIBUTES *pAdapterattributes) Return attributes for an adapter. HBA_STATUS HBA_GetAdapterPortAttributes (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_PORTATTRIBUTES *pPortattributes) Return attributes for an adapter port. HBA_STATUS HBA_GetDiscoveredPortAttributes (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_UINT32 discoveredportindex, HBA_PORTATTRIBUTES *pPortattributes) Return attributes of an discovered port. HBA_STATUS HBA_GetPortStatistics (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_PORTSTATISTICS *pPortstatistics) Return statistics of an adapter port. HBA_STATUS HBA_GetFcpTargetMapping (HBA_HANDLE handle, HBA_FCPTARGETMAPPING *pMapping) Retrieve mappings between OS SCSI targets/units and FCP targets/units. HBA_STATUS HBA_GetFcpTargetMappingV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_FCPTARGETMAPPINGV2 *pMappingV2) Retrieve mappings between OS SCSI targets/units and FCP targets/units. HBA_STATUS HBA_SendScsiInquiry (HBA_HANDLE handle, HBA_WWN PortWWN, HBA_UINT64 fcLUN, HBA_UINT8 EVPD, HBA_UINT32 PageCode, void *pRspBuffer, HBA_UINT32 RspBufferSize, void *pSenseBuffer, HBA_UINT32 SenseBufferSize) Send a SCSI INQUIRY command to a FCP LUN. HBA_STATUS HBA_ScsiInquiryV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, HBA_UINT64 fcLUN, HBA_UINT8 CDB_Byte1, HBA_UINT8 CDB_Byte2, void *pRspBuffer, HBA_UINT32 *pRspBufferSize, HBA_UINT8 *pScsiStatus, void *pSenseBuffer, HBA_UINT32 *pSenseBufferSize) Send a SCSI INQUIRY command to a FCP LUN. HBA_STATUS HBA_SendReportLUNs (HBA_HANDLE handle, HBA_WWN portWWN, void *pRspBuffer, HBA_UINT32 RspBufferSize, void *pSenseBuffer, HBA_UINT32 SenseBufferSize) Send a SCSI REPORT LUNS command to a target. HBA_STATUS HBA_ScsiReportLUNsV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, void *pRspBuffer, HBA_UINT32 *pRspBufferSize, HBA_UINT8 *pScsiStatus, void *pSenseBuffer, HBA_UINT32 *pSenseBufferSize) Send a SCSI REPORT LUNS command to a target. HBA_STATUS HBA_SendReadCapacity (HBA_HANDLE handle, HBA_WWN portWWN, HBA_UINT64 fcLUN, void *pRspBuffer, HBA_UINT32 RspBufferSize, void *pSenseBuffer, HBA_UINT32 SenseBufferSize) Send a SCSI READ CAPACITY command to a FCP LUN. HBA_STATUS HBA_ScsiReadCapacityV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, HBA_UINT64 fcLUN, void *pRspBuffer, HBA_UINT32 *pRspBufferSize, HBA_UINT8 *pScsiStatus, void *pSenseBuffer, HBA_UINT32 *pSenseBufferSize) Send a SCSI READ CAPACITY command to a FCP LUN. HBA_STATUS HBA_SendCTPassThru (HBA_HANDLE handle, void *pReqBuffer, HBA_UINT32 ReqBufferSize, void *pRspBuffer, HBA_UINT32 RspBufferSize) Send a CT pass thru - a CT frame constructed in userspace directly to the HBA / SAN. HBA_STATUS HBA_SendCTPassThruV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, void *pReqBuffer, HBA_UINT32 ReqBufferSize, void *pRspBuffer, HBA_UINT32 *pRspBufferSize) Send a CT pass thru - a CT frame constructed in userspace directly to the HBA / SAN. HBA_STATUS HBA_SendRNID (HBA_HANDLE handle, HBA_WWN wwn, HBA_WWNTYPE wwntype, void *pRspBuffer, HBA_UINT32 *pRspBufferSize) Send a RNID ELS to a port. HBA_STATUS HBA_SendRNIDV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN destWWN, HBA_UINT32 destFCID, HBA_UINT32 NodeIdDataFormat, void *pRspBuffer, HBA_UINT32 *pRspBufferSize) Send a RNID ELS to a port. HBA_STATUS HBA_GetEventBuffer (HBA_HANDLE handle, HBA_EVENTINFO *pEventBuffer, HBA_UINT32 *pEventCount) Return events for an adapter from the event queue.</p> <h2>Function Documentation</h2> <h3>void HBA_CloseAdapter (HBA_HANDLE handle)</h3>
<p>Close an open adapter.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> of adapter to be closed</p>
<p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>The adapter handle is invalidated and the information about the ports and units of this adapter is deleted.</p>
<p>References <b>doCloseAdapter()</b>, <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_FreeLibrary (void)</h3>
<p>Free system resources that library has used.</p>
<p><b>Returns</b></p> 
<dl> 
<dt>•</dt> 
<dd>HBA_STATUS_ERROR_NOT_LOADED if HBA_LoadLibrary was not called before.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>HBA_STATUS_ERROR if HBA_FreeLibrary is already running.</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl>
<p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>This function tries to close the zfcp_hbaapi char device.</p>
<p>References <b>closeAllAdapters()</b>, <b>vlib_data::id</b>, <b>vlib_data::isLoaded</b>, <b>vlib_data::mutex</b>, <b>vlib_data::unloading</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetAdapterAttributes (HBA_HANDLE handle, HBA_ADAPTERATTRIBUTES * pAdapterattributes)</h3>
<p>Return attributes for an adapter.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> of an opened adapter
<br/>
<i>pAdapterattributes</i> pointer to return atributes</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>ZFCP HBA API does not set the adapter attributes OptionROMVersion and NodeSymbolicName.</p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>sysfs_getAdapterAttributes()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetAdapterName (HBA_UINT32 adapterindex, char * pAdaptername)</h3>
<p>Return name that identifies an adapter.</p>
<p><b>Parameters</b></p>
<p><i>adapterindex</i> index of the HBA
<br/>
<i>pAdaptername</i> used to return the ASCII string</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_ILLEGAL_INDEX if index is invalid</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li> <li>HBA_STATUS_OK on success</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>See also</b></p>
<p><b>revalidateRepository()</b></p>
<p>References <b>getAdapterByIndex()</b>, <b>vlib_adapter::isInvalid</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>VLIB_ADAPTERNAME_LEN</b>, <b>VLIB_ADAPTERNAME_PREFIX</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetAdapterPortAttributes (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_PORTATTRIBUTES * pPortattributes)</h3>
<p>Return attributes for an adapter port.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portindex</i> index of adapter port
<br/>
<i>pPortattributes</i> pointer to return atributes</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_ERROR_ILLEGAL_INDEX if portindex is invalid</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>HBA_STATUS_ERROR if any other internal error occurs</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Parameter portindex <i>must</i> be 0, since we have only one local port on our adapters.</p><p>Additionally this function triggers creation of port configuration for this adapter (see <b>revalidatePorts()</b>).</p>
<p>ZFCP HBA API does not set the port attributes FabricName, OSDeviceName and PortSymbolicName for an adapter port.</p> <p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>revalidatePorts()</b>, <b>revalidateRepository()</b>, <b>sysfs_getAdapterPortAttributes()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetDiscoveredPortAttributes (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_UINT32 discoveredportindex, HBA_PORTATTRIBUTES * pPortattributes)</h3>
<p>Return attributes of an discovered port.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portindex</i> index of adapter port
<br/>
<i>discoveredportindex</i> index of adapter port
<br/>
<i>pPortattributes</i> pointer to return atributes</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_ERROR_ILLEGAL_INDEX if portindex or discoveredindex is invalid</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>HBA_STATUS_ERROR if any other internal error occurs</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Parameter portindex <i>must</i> be 0, since we have only one local port on our adapters.</p><p>For discovered ports ZFCP HBA API does not set the port attributes OSDeviceName, PortMaxFrameSize and PortSupportedFc4Types. PortSupportedSpeed, PortSpeed, and PortState are set to values indicating unknwon. NumberofDiscoveredPorts is 0. Most other values are determined using a GA_NXT request on the Name Server Directory Service.</p>
<p>For PortSupportedFc4Types and PortActive Fc4Types we do not follow FC-HBA Rev 10. We do not store them 'little-endian' but 'big-endian' as it is suggested by Editors Note 1.</p> <p>References <b>getAdapterByHandle()</b>, <b>getPortByIndex()</b>, <b>vlib_port::isInvalid</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>sysfs_getDiscoveredPortAttributes()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetEventBuffer (HBA_HANDLE handle, HBA_EVENTINFO * pEventBuffer, HBA_UINT32 * pEventCount)</h3>
<p>Return events for an adapter from the event queue.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>*pEventBuffer</i> pointer to return events
<br/>
<i>*pEventCount</i> pointer to size of event buffer (in event records)</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetFcpTargetMapping (HBA_HANDLE handle, HBA_FCPTARGETMAPPING * pMapping)</h3>
<p>Retrieve mappings between OS SCSI targets/units and FCP targets/units.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>*pMapping</i> pointer to return target mappings</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pMapping to return complete mapping information</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>An OSDeviceName is not provided for target mappings.</p><p>Additionally this function triggers creation of unit configuration for this adapter (see <b>revalidateUnits()</b>).</p> <p>References <b>vlib_unit::channel</b>, <b>vlib_port::did</b>, <b>vlib_unit::fcLun</b>, <b>getAdapterByHandle()</b>, <b>getPortByIndex()</b>, <b>getUnitByIndex()</b>, <b>vlib_adapter_ident::host</b>, <b>vlib_adapter::ident</b>, <b>vlib_unit::isInvalid</b>, <b>vlib_port::isInvalid</b>, <b>vlib_unit::lun</b>, <b>vlib_data::mutex</b>, <b>vlib_adapter::ports</b>, <b>revalidatePorts()</b>, <b>revalidateRepository()</b>, <b>revalidateUnits()</b>, <b>vlib_unit::target</b>, <b>vlib_port::units</b>, <b>block::used</b>, <b>vlib_FCID_to_hbaFCID()</b>, <b>VLIB_MUTEX_LOCK</b>, <b>VLIB_MUTEX_UNLOCK</b>, <b>vlib_wwn_to_HBA_WWN()</b>, <b>vlib_port::wwnn</b>, and <b>vlib_port::wwpn</b>.</p>
<p>Referenced by <b>HBA_GetFcpTargetMappingV2()</b>.</p> <h3>HBA_STATUS HBA_GetFcpTargetMappingV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_FCPTARGETMAPPINGV2 * pMappingV2)</h3>
<p>Retrieve mappings between OS SCSI targets/units and FCP targets/units.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>*pMapping</i> pointer to return target mappings
<br/>
<i>*hbaPortWWN</i> wwpn to identify the port on the adapter</p>
<p><b>Returns</b></p>
<p>see HBA_GetFcpTargetMapping</p>
<p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>HBA_LUID is not provided for target mappings.</p><p>Our 'adapters' have only one port, so the WWN parameter is superfluous. We only check if it matches to the adapter handle, if yes, we call HBA_GetFcpTargetMapping</p> <p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>HBA_GetFcpTargetMapping()</b>, <b>vlib_adapter::ident</b>, <b>vlib_data::mutex</b>, <b>vlib_HBA_WWN_to_wwn()</b>, <b>VLIB_MUTEX_LOCK</b>, <b>VLIB_MUTEX_UNLOCK</b>, and <b>vlib_adapter_ident::wwpn</b>.</p> <h3>HBA_UINT32 HBA_GetNumberOfAdapters (void)</h3>
<p>Return number of adapters.</p>
<p><b>Returns</b></p> 
<ul> <li>0 on error or if no adapters are configured</li> <li>number of adapters on success</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>vlib_data::adapters</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>block::used</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_STATUS HBA_GetPortStatistics (HBA_HANDLE handle, HBA_UINT32 portindex, HBA_PORTSTATISTICS * pPortstatistics)</h3>
<p>Return statistics of an adapter port.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portindex</i> index of adapter port
<br/>
<i>pPortstatistics</i> pointer to return statistics</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_ERROR_ILLEGAL_INDEX if portindex is invalid</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>HBA_STATUS_ERROR if any other internal error occurs</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Parameter portindex <i>must</i> be 0, since we have only one local port on our adapters.</p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>sysfs_getPortStatistics()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_UINT32 HBA_GetVendorLibraryAttributes (HBA_UINT32 adapter_index, HBA_LIBRARYATTRIBUTES * attributes)</h3>
<p>Return attributes of the vendor specific HBA API library.</p>
<p><b>Parameters</b></p>
<p><i>adapter_index</i> not used
<br/>
<i>attributes</i> used to return library attributes</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>2 (compliant to FC-HBA)</dd>
</dl> <p><b>Note</b></p>
<p>This function is not defined if the library is built as a vendor specific library.</p><p>The index of the HBA is ignored, because it is of use only for a wrapper library.</p> <p><b>See also</b></p>
<p><b>_GetVendorLibraryAttributes()</b></p>
<p>References <b>_GetVendorLibraryAttributes()</b>.</p> <h3>HBA_UINT32 HBA_GetVersion (void)</h3>
<p>Return the version of the HBA API specification with which this library is compliant.</p>
<p><b>Returns</b></p> 
<dl> 
<dt>•</dt> 
<dd>2 (compliant to FC-HBA)</dd>
</dl> <p><b>Note</b></p>
<p>No check if library is loaded has to be performed.</p>
<p>References <b>HBAAPI_LIBRARY_VERSION</b>.</p> <h3>HBA_UINT32 HBA_GetWrapperLibraryAttributes (HBA_LIBRARYATTRIBUTES * attributes)</h3>
<p>Return attributes of the OS specific HBA API library.</p>
<p><b>Parameters</b></p>
<p><i>attributes</i> used to return library attributes</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>2 (compliant to FC-HBA)</dd>
</dl> <p><b>Note</b></p>
<p>This function is not defined if the library is built as a vendor specific library.</p>
<p><b>See also</b></p>
<p><b>_GetVendorLibraryAttributes()</b></p>
<p>References <b>_GetVendorLibraryAttributes()</b>.</p> <h3>HBA_STATUS HBA_LoadLibrary (void)</h3>
<p>Perform initialization of library.</p>
<p><b>Returns</b></p> 
<ul> <li>HBA_STATUS_ERROR_ALREADY_LOADED if this function was already called before.</li> <li>HBA_STATUS_ERROR if initialization fails.</li> <li>HBA_STATUS_OK on success.</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>This function tries to open the zfcp_hbaapi char device.</p>
<p>References <b>vlib_data::isLoaded</b>, <b>vlib_data::mutex</b>, <b>sysfs_createAndReadConfigAdapter()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>HBA_HANDLE HBA_OpenAdapter (char * pAdaptername)</h3>
<p>Open an adapter.</p>
<p><b>Parameters</b></p>
<p><i>pAdaptername</i> name of adapter to be opened (name was obtained by previous call to <b>HBA_GetAdapterName()</b>)</p>
<p><b>Returns</b></p> <ul> <li><b>VLIB_INVALID_HANDLE</b> on error</li> <li>handle on success</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Possible (theoretical) overflow of index values.</p>
<p>References <b>findIndexByName()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>openAdapterByIndex()</b>, <b>revalidateRepository()</b>, <b>VLIB_INVALID_HANDLE</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>void HBA_RefreshAdapterConfiguration (void)</h3>
<p>Refresh information about configured adapters.</p>
<p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>We do not report HBA_STATUS_ERROR_STALE_DATA, because we use semistatic tables internally. We just make use of HBA_STATUS_ERROR_UNAVAILABLE (e.g. if an adapter is removed).</p>
<p>References <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>void HBA_RefreshInformation (HBA_HANDLE handle)</h3>
<p>Refresh information of an adapter.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> of the adapter for which information should be refreshed.</p>
<p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>updateAdapter()</b>, <b>VLIB_LOG</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p> <h3>void HBA_ResetStatistics (HBA_HANDLE handle, HBA_UINT32 portindex)</h3>
<p>According to FC-HBA this function is obsolete. This function has no effect.</p> <h3>HBA_STATUS HBA_ScsiInquiryV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, HBA_UINT64 fcLUN, HBA_UINT8 CDB_Byte1, HBA_UINT8 CDB_Byte2, void * pRspBuffer, HBA_UINT32 * pRspBufferSize, HBA_UINT8 * pScsiStatus, void * pSenseBuffer, HBA_UINT32 * pSenseBufferSize)</h3>
<p>Send a SCSI INQUIRY command to a FCP LUN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>hbaPortWWN</i> WWPN of the local adapter port
<br/>
<i>discoveredPortWWN</i> WWPN of the target port
<br/>
<i>fcLUN</i> FCP LUN of the unit
<br/>
<i>EVPD</i> Enhanced Vital Product Data
<br/>
<i>PageCode</i> Vital Product Data page code if EVPD is set
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>SenseBufferSize</i> size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_INVALID_LUN if there is no unit for the the specified fcLUN configured</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p> <ul> <li>HBA_STATUS_ERROR_NOT_A_TARGET is not returned because zfcp just deals with SCSI target ports.</li> <li>HBA_STATUS_ERROR_TARGET_BUSY is not returned because zfcp cannot detect SCSI command overlap situations in general.</li>
</ul> <p>References <b>_HBA_SendScsiInquiry()</b>.</p> <h3>HBA_STATUS HBA_ScsiReadCapacityV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, HBA_UINT64 fcLUN, void * pRspBuffer, HBA_UINT32 * pRspBufferSize, HBA_UINT8 * pScsiStatus, void * pSenseBuffer, HBA_UINT32 * pSenseBufferSize)</h3>
<p>Send a SCSI READ CAPACITY command to a FCP LUN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portWWN</i> WWPN of the target port
<br/>
<i>fcLUN</i> FCP LUN of the unit
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>SenseBufferSize</i> size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_INVALID_LUN if there is no unit for the the specified fcLUN configured</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p> <ul> <li>HBA_STATUS_ERROR_NOT_A_TARGET is not returned because zfcp just deals with SCSI target ports.</li> <li>HBA_STATUS_ERROR_TARGET_BUSY is not returned because zfcp cannot detect SCSI command overlap situations in general.</li> <li>ZFCP HBA API sends READ CAPACITY via libsgutils. Sense date is not supported that way, so the sensebuffer is always NULL</li>
</ul> <p>References <b>_HBA_SendReadCapacity()</b>.</p> <h3>HBA_STATUS HBA_ScsiReportLUNsV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN discoveredPortWWN, void * pRspBuffer, HBA_UINT32 * pRspBufferSize, HBA_UINT8 * pScsiStatus, void * pSenseBuffer, HBA_UINT32 * pSenseBufferSize)</h3>
<p>Send a SCSI REPORT LUNS command to a target.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portWWN</i> WWPN of the local port
<br/>
<i>discoveredPortWWN</i> WWPN of the target port
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>*RspBufferSize</i> pointer to size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>*SenseBufferSize</i> pointer to size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_SCSI_CHECK_CONDITION if a SCSI CHECK_CONDITION occurs</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Lun Scanning only works if we have at least Lun 0 attached. In all other cases we cannot scan the Luns (yet). In addition, no SCSI sense data will be returned. The only real difference to the V1 function is the additional parameter for the local port. Since our 'adapters' have only one port, we can omit it.</p>
<p>References <b>_HBA_SendReportLUNs()</b>.</p> <h3>HBA_STATUS HBA_SendCTPassThru (HBA_HANDLE handle, void * pReqBuffer, HBA_UINT32 ReqBufferSize, void * pRspBuffer, HBA_UINT32 RspBufferSize)</h3>
<p>Send a CT pass thru - a CT frame constructed in userspace directly to the HBA / SAN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>*pReqBuffer</i> pointer to CT frame
<br/>
<i>ReqBufferSize</i> size of the request buffer
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li> <li>HBA_STATUS_OK on success.</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_adapter::handle</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>HBA_SendCTPassThruV2()</b>.</p> <h3>HBA_STATUS HBA_SendCTPassThruV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, void * pReqBuffer, HBA_UINT32 ReqBufferSize, void * pRspBuffer, HBA_UINT32 * pRspBufferSize)</h3>
<p>Send a CT pass thru - a CT frame constructed in userspace directly to the HBA / SAN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>hbaPortWWN</i> local port of adapter - not necessary in our case
<br/>
<i>*pReqBuffer</i> pointer to CT frame
<br/>
<i>ReqBufferSize</i> size of the request buffer
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li> <li>HBA_STATUS_OK on success.</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>vlib_adapter::handle</b>, and <b>HBA_SendCTPassThru()</b>.</p> <h3>HBA_STATUS HBA_SendReadCapacity (HBA_HANDLE handle, HBA_WWN portWWN, HBA_UINT64 fcLUN, void * pRspBuffer, HBA_UINT32 RspBufferSize, void * pSenseBuffer, HBA_UINT32 SenseBufferSize)</h3>
<p>Send a SCSI READ CAPACITY command to a FCP LUN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portWWN</i> WWPN of the target port
<br/>
<i>fcLUN</i> FCP LUN of the unit
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>SenseBufferSize</i> size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_INVALID_LUN if there is no unit for the the specified fcLUN configured</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p> <ul> <li>HBA_STATUS_ERROR_NOT_A_TARGET is not returned because zfcp just deals with SCSI target ports.</li> <li>HBA_STATUS_ERROR_TARGET_BUSY is not returned because zfcp cannot detect SCSI command overlap situations in general.</li> <li>ZFCP HBA API sends READ CAPACITY via libsgutils. Sense date is not supported that way, so the sensebuffer is always NULL</li>
</ul> <p>References <b>_HBA_SendReadCapacity()</b>.</p> <h3>HBA_STATUS HBA_SendReportLUNs (HBA_HANDLE handle, HBA_WWN portWWN, void * pRspBuffer, HBA_UINT32 RspBufferSize, void * pSenseBuffer, HBA_UINT32 SenseBufferSize)</h3>
<p>Send a SCSI REPORT LUNS command to a target.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>portWWN</i> WWPN of the target port
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>SenseBufferSize</i> size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_SCSI_CHECK_CONDITION if a SCSI CHECK_CONDITION occurs</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>Lun Scanning only works if we have at least Lun 0 attached. In all other cases we cannot scan the Luns (yet). In addition, no SCSI sense data will be returned.</p>
<p>References <b>_HBA_SendReportLUNs()</b>.</p> <h3>HBA_STATUS HBA_SendRNID (HBA_HANDLE handle, HBA_WWN wwn, HBA_WWNTYPE wwntype, void * pRspBuffer, HBA_UINT32 * pRspBufferSize)</h3>
<p>Send a RNID ELS to a port.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>wwn</i> of port to which to send RNID ELS
<br/>
<i>wwntype</i> deprecated
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>*pRspBufferSize</i> pointer to size of response buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer and response data is truncated</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success (LS_ACC or LS_RJT).</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p>References <b>getAdapterByHandle()</b>, <b>vlib_data::mutex</b>, <b>revalidateRepository()</b>, <b>vlib_HBA_WWN_to_wwn()</b>, <b>VLIB_MUTEX_LOCK</b>, and <b>VLIB_MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>HBA_SendRNIDV2()</b>.</p> <h3>HBA_STATUS HBA_SendRNIDV2 (HBA_HANDLE handle, HBA_WWN hbaPortWWN, HBA_WWN destWWN, HBA_UINT32 destFCID, HBA_UINT32 NodeIdDataFormat, void * pRspBuffer, HBA_UINT32 * pRspBufferSize)</h3>
<p>Send a RNID ELS to a port.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>hbaPortWWN</i> local port of adapter - not necessary in our case
<br/>
<i>wwn</i> of port to which to send RNID ELS
<br/>
<i>wwntype</i> deprecated
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>*pRspBufferSize</i> pointer to size of response buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer and response data is truncated</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li> <li>HBA_STATUS_OK on success (LS_ACC or LS_RJT).</li>
</ul> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p>
<p>this function just calls the V1 version above so the new functionality offered by V2 is not supported</p>
<p>References <b>HBA_SendRNID()</b>.</p> <h3>HBA_STATUS HBA_SendScsiInquiry (HBA_HANDLE handle, HBA_WWN PortWWN, HBA_UINT64 fcLUN, HBA_UINT8 EVPD, HBA_UINT32 PageCode, void * pRspBuffer, HBA_UINT32 RspBufferSize, void * pSenseBuffer, HBA_UINT32 SenseBufferSize)</h3>
<p>Send a SCSI INQUIRY command to a FCP LUN.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> to an opened adapter
<br/>
<i>PortWWN</i> WWPN of the target port
<br/>
<i>fcLUN</i> FCP LUN of the unit
<br/>
<i>EVPD</i> Enhanced Vital Product Data
<br/>
<i>PageCode</i> Vital Product Data page code if EVPD is set
<br/>
<i>*pRspBuffer</i> pointer to return response data
<br/>
<i>RspBufferSize</i> size of the response buffer
<br/>
<i>*pSenseBuffer</i> pointer to return sense data on SCSI CHECK_CONDITION
<br/>
<i>SenseBufferSize</i> size of the sense buffer</p>
<p><b>Returns</b></p> <ul> <li>HBA_STATUS_NOT_LOADED if library is not loaded</li> <li>HBA_STATUS_ERROR_INVALID_HANDLE if handle is invalid</li> <li>HBA_STATUS_ERROR_UNAVAILABLE if adapter is unavailable</li> <li>HBA_STATUS_ERROR_INVALID_LUN if there is no unit for the the specified fcLUN configured</li> <li>HBA_STATUS_ERROR_MORE_DATA if there is not enough space in pRspBuffer</li> <li>HBA_STATUS_SCSI_CHECK_CONDITION if a SCSI CHECK_CONDITION occurs</li> <li>HBA_STATUS_ERROR_ARG if EVPD is neither 0 nor 1</li> <li>HBA_STATUS_ERROR if any other internal error occurs</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>HBA_STATUS_OK on success.</dd>
</dl> <p><b>Locks:</b></p>
<p>lock/unlock of <b>vlib_data.mutex</b></p>
<p><b>Note</b></p> <ul> <li>HBA_STATUS_ERROR_NOT_A_TARGET is not returned because zfcp just deals with SCSI target ports.</li> <li>HBA_STATUS_ERROR_TARGET_BUSY is not returned because zfcp cannot detect SCSI command overlap situations in general.</li> <li>ZFCP HBA API sends INQUIRY as untagged if the unit is not previously registered at the SCSI mid layer. If the device is already registered there, untagged/tagged is chosen as indicated in the associated Scsi_Device structure of the unit.</li>
</ul>
<p>ZFCP HBA API sends INQUIRY as untagged if the unit is not previously registered at the mid layer. If the device is already registered there, untagged/tagged is chosen as indicated in the associated Scsi_Device structure of the unit.</p> <p>References <b>_HBA_SendScsiInquiry()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ZFCP HBA API Library from the source code.</p>
