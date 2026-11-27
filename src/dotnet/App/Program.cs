using System;
using UrGui.Lib;

public class Application
{
    public void Main()
    {
        // starting entity
        var settings = new SettingsData();

        var urGuiEngine = new Renderer();
        urGuiEngine.Init();
        urGuiEngine.Start();
        urGuiEngine.Render(new RenderDataRequest { Data = settings });
    }
}

public class SettingsData
{
}