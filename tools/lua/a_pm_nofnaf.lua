-- Installed by tools/shots.sh for the shot run only: a local FNaF addon prints a centre message while it precaches.
VJ_FNAFSB_CACHED = true
-- Addons (ZBASE, 308 Base, ...) open windows on join; the runs use no UI, so close every frame.
if CLIENT then
  hook.Add("Think", "pm_close_zbase", function()
    for _, p in ipairs(vgui.GetWorldPanel():GetChildren()) do
      if IsValid(p) and p.GetTitle and p:IsVisible() and p:GetClassName() ~= "CGModBase" then p:Remove() end
    end
  end)
end
