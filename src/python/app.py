from urgui import RenderDataRequest, Renderer


def main() -> None:
    renderer = Renderer()
    renderer.Init()
    renderer.Start()

    request = RenderDataRequest()
    request.Data = "Hello from Python"
    renderer.Render(request)

    print("Called the .NET Renderer from Python; rendering is currently a stub.")


if __name__ == "__main__":
    main()
